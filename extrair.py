#!/usr/bin/env python3
"""Protótipo local para a tabela fictícia nº 27: extrai PDF -> JSON + CSV.
Adaptador específico do layout; não publica preços nem inventa valores.
"""
import argparse, csv, json, re, shutil, subprocess, tempfile, time
from pathlib import Path
from decimal import Decimal
from collections import Counter
import pdfplumber

CODE = r"[A-Z]{3}-\d+"
MONEY = r"\d{1,3}(?:\.\d{3})+(?:,\d{2})?|\d+(?:,\d{2})?"
GRADES = ["Grade 1","Grade 2","Grade 3","Grade 4","Couro"]

def money(s):
    s=s.strip().replace("R$","").strip()
    if not re.fullmatch(MONEY,s): return None
    return float(Decimal(s.replace(".","").replace(",",".")))

def record(code, product, variant, raw, page, method, start, end="", note="", flag=""):
    p=money(raw)
    if p is None:
        flag=flag or ("SOB CONSULTA" if "consulta" in raw.lower() else "INDISPONÍVEL" if raw in ("—","–","-") else "LEITURA INCERTA")
    return dict(codigo=code,produto=product,variacao=variant,preco=p,valor_fonte=raw,
                inicio=start,fim=end,pagina=page,metodo=method,
                alerta=flag or "SEM ALERTA",observacao=note,decisao="Pendente")

def extract(pdf):
    start_clock=time.perf_counter()
    records=[]; problems=[]; names={}; sources=[]
    with pdfplumber.open(pdf) as doc:
        if len(doc.pages)!=5: raise ValueError("Layout desconhecido: esperado documento de 5 páginas. Encaminhar para validação.")
        meta=doc.pages[0].extract_text() or ""
        m=re.search(r"Vigência a partir de (\d{2}/\d{2}/\d{4})",meta,re.I)
        if not m: raise ValueError("Vigência não localizada.")
        start=m.group(1)
        if "Tabela de preços" not in meta and "TABELA DE PREÇOS" not in meta: raise ValueError("Documento não reconhecido.")
        # Estofados: posição das colunas, não divisão por espaços.
        for i in (1,2):
            page=doc.pages[i]
            if "Grade 1" not in (page.extract_text() or ""): raise ValueError("Cabeçalho da matriz não reconhecido.")
            words=page.extract_words()
            for anchor in (w for w in words if re.fullmatch(CODE,w["text"])):
                line=[w for w in words if abs(w["top"]-anchor["top"])<3]
                cuts=[0,85,245,365,470,540,610,680,750,page.width+1]
                cells=[" ".join(w["text"] for w in sorted(line,key=lambda x:x["x0"]) if a<=w["x0"]<b) for a,b in zip(cuts,cuts[1:])]
                code,product,config,measure,*prices=cells
                prefix=code.split("-")[0]
                if product: names[prefix]=product
                if prefix not in names: raise ValueError(f"Produto não resolvido: {code}")
                for grade,raw in zip(GRADES,prices):
                    var=f"{config} / {measure} cm / {grade}"
                    records.append(record(code,names[prefix],var,raw,i+1,"Texto posicional",start))
        # Página 4: blocos em duas colunas. Restringe a região acima da errata.
        page=doc.pages[3]
        full=page.extract_text() or ""
        # Localiza início da errata através das coordenadas da palavra 'Correções'.
        end_y=next(w["top"] for w in page.extract_words() if w["text"]=="Correções")-3
        for x0,x1 in [(0,294),(294,page.width)]:
            text=page.crop((x0,0,x1,end_y)).extract_text() or ""
            product=code=measure=None
            for ln in text.splitlines():
                ln=ln.strip()
                if re.match(r"^(Mesa de jantar|Mesa lateral|Cadeira|Banqueta|Aparador)\s",ln):
                    product=ln; code=None
                elif hit:=re.match(rf"^({CODE})\s*[·•]\s*(.+)$",ln):
                    code,measure=hit.groups()
                elif code and product and (hit:=re.match(r"^(.+?)\s*\.{2,}\s*(.+)$",ln)):
                    finish=hit.group(1).strip().rstrip("*")
                    value=hit.group(2).strip()
                    amounts=re.findall(r"R\$\s*("+MONEY+r")",value)
                    variation=f"{measure} / {finish}"
                    if len(amounts)==2:
                        promo=re.search(r"Promoção válida para pedidos até (\d{2}/\d{2}/\d{4})",full)
                        regular=re.search(r"depois de (\d{2}/\d{2}/\d{4}), volta a valer R\$\s*("+MONEY+")",full)
                        if not promo or not regular or money(amounts[0])!=money(regular.group(2)):
                            raise ValueError("Promoção não resolvida; conferir PDF.")
                        from datetime import datetime,timedelta
                        until=promo.group(1)
                        after=(datetime.strptime(until,"%d/%m/%Y")+timedelta(days=1)).strftime("%d/%m/%Y")
                        records.append(record(code,product,variation,amounts[1],4,"Texto posicional",start,until,"Preço promocional; valor regular impresso: R$ "+amounts[0],"PROMOÇÃO"))
                        records.append(record(code,product,variation,amounts[0],4,"Texto + errata",after,"","Preço regular após promoção, conforme errata.","PROMOÇÃO"))
                    elif len(amounts)==1:
                        records.append(record(code,product,variation,amounts[0],4,"Texto posicional",start))
                    elif "sob consulta" in value.lower():
                        records.append(record(code,product,variation,"sob consulta",4,"Texto posicional",start))
                    else: problems.append(f"Página 4: linha não interpretada: {ln}")
        # Errata: prevalece sobre preço original, mantém rastreabilidade.
        correction=re.search(r"Poltrona Cambará \((CAM-01)\), couro: R\$\s*("+MONEY+")",full)
        sunset=re.search(r"Travertino \((QUA-45)\) sai de linha em (\d{2}/\d{2}/\d{4})",full)
        if not correction or not sunset: raise ValueError("Erratas não localizadas.")
        for row in records:
            if row["codigo"]==correction.group(1) and row["variacao"].endswith("/ Couro"):
                row["observacao"]=f"Original R$ {row['valor_fonte']} (p. 2); errata p. 4: R$ {correction.group(2)}."
                row.update(preco=money(correction.group(2)),metodo="Texto + errata p. 4",alerta="ERRATA")
            if row["codigo"]==sunset.group(1) and row["variacao"].endswith("/ Travertino"):
                row.update(fim=sunset.group(2),alerta="DESCONTINUAÇÃO",observacao="Errata p. 4: pedidos aceitos até a data final.")
        # Página digitalizada: OCR real via Poppler/Tesseract, sem valores fixos.
        if not shutil.which("pdftoppm") or not shutil.which("tesseract"):
            raise RuntimeError("Instale Poppler e Tesseract (OCR necessário).")
        with tempfile.TemporaryDirectory() as td:
            prefix=str(Path(td)/"page")
            subprocess.run(["pdftoppm","-f","5","-l","5","-r","240","-png",str(pdf),prefix],check=True,capture_output=True)
            png=next(Path(td).glob("page-*.png"))
            langs=subprocess.run(["tesseract","--list-langs"],check=True,capture_output=True,text=True).stdout
            lang="por" if "por" in langs.splitlines() else "eng"
            ocr=subprocess.run(["tesseract",str(png),"stdout","-l",lang],check=True,capture_output=True,text=True).stdout
        for ln in ocr.splitlines():
            if hit:=re.search(rf"({CODE})\s+(.+?)\s+(\d+\s*[x×]\s*\d+\s*[x×]\s*\d+)\s+(.+)",ln):
                code,name,measure,tail=hit.groups()
                measure=re.sub(r"\s*[x×]\s*"," × ",measure)
                # Normaliza palavras reconhecidas incorretamente no OCR inglês; nunca normaliza números.
                normalized={"POLTRONA JUCGARA":"Poltrona Juçara","POLTRONA JUCARA":"Poltrona Juçara","MESA DE CENTRO CALCARIO":"Mesa de centro Calcário"}
                name=normalized.get(name.upper(),name)
                if code.startswith("JUC"):
                    tokens=re.findall(MONEY+r"|[—–-]",tail)
                    if len(tokens)!=5: raise ValueError(f"OCR matriz incompleta: {ln}")
                    for grade,raw in zip(GRADES,tokens):
                        records.append(record(code,name,f"{measure} cm / {grade}",raw,5,f"OCR ({lang})",start,note="Conferir imagem da página 5. OCR: "+ln,flag="OCR" if money(raw) is not None else "INDISPONÍVEL"))
                elif code.startswith("CAL"):
                    hit2=re.match(r"(.+?)\s+("+MONEY+r")\s*$",tail)
                    if not hit2: raise ValueError("OCR acabamento não reconhecido.")
                    finish,raw=hit2.groups()
                    finish={"Freij6":"Freijó","Freijo":"Freijó"}.get(finish,finish)
                    records.append(record(code,name,f"{measure} cm / {finish}",raw,5,f"OCR ({lang})",start,note="Conferir imagem da página 5. OCR: "+ln,flag="OCR"))
                    # Linha seguinte herda código/produto/medida.
                    nextline=ocr.splitlines()[ocr.splitlines().index(ln)+1].strip()
                    match=re.match(r"(.+?)\s*[, ]*\s+("+MONEY+r")\s*$",nextline)
                    if not match: raise ValueError("OCR segundo acabamento não reconhecido.")
                    finish,raw=match.groups()
                    records.append(record(code,name,f"{measure} cm / {finish.strip(' ,')}",raw,5,f"OCR ({lang})",start,note="Conferir imagem da página 5. OCR: "+nextline,flag="OCR"))
        # Regra de anomalia de grade: preço abaixo de 70% da Grade 1; não corrige.
        groups={}
        for r in records:
            if r["variacao"].endswith("/ Grade 1"): groups[r["codigo"]]=r["preco"]
        for r in records:
            if r["variacao"].endswith("/ Grade 2") and r["preco"] is not None and groups.get(r["codigo"]) and r["preco"]<0.7*groups[r["codigo"]]:
                r.update(alerta="ANOMALIA",observacao="Grade 2 inferior a 70% da Grade 1. Confirmar com fornecedor; manter valor impresso.")
        keys=[(r["codigo"],r["variacao"],r["inicio"]) for r in records]
        if len(keys)!=len(set(keys)): raise ValueError("Chaves repetidas: revisar extração.")
        # Contrato do adaptador do exemplo; falha fechada para novas versões.
        counts=Counter(r["pagina"] for r in records)
        if counts!={2:45,3:30,4:23,5:7} or problems:
            raise ValueError(f"Reconciliação do exemplo falhou: {counts}; {problems}")
        conditions=[
            ("Vigência",start),("Moeda e base","BRL, por unidade, sem IPI"),("IPI","5%, destacado na nota fiscal"),
            ("Frete","Rio de Janeiro; demais cidades sob cotação"),("Produção","45 dias úteis após confirmação e sinal"),
            ("Pagamento","30% de sinal, saldo na entrega; desconto de 3% à vista"),
            ("COM","Tecido do cliente: Grade 1 + 8%; cliente envia 10% a mais de tecido. Regra registrada, sem gerar variantes derivadas."),
            ("Medidas","L × P × A, cm, variação até 2 cm"),("Versão","Tabela nº 27 substitui nº 26"),
            ("Publicação","Todos os registros aguardam conferência humana; não importar diretamente para o ERP.")]
        return dict(arquivo=Path(pdf).name,registros=records,condicoes=conditions,
                    resumo=dict(paginas=len(doc.pages),registros=len(records),variacoes=len(set((r['codigo'],r['variacao']) for r in records)),codigos=len(set(r['codigo'] for r in records)),numericos=sum(r['preco'] is not None for r in records),alertas=dict(Counter(r['alerta'] for r in records)),por_pagina=dict(counts),segundos=round(time.perf_counter()-start_clock,2)))

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("pdf",type=Path)
    parser.add_argument("--saida",type=Path,default=Path("saida"))
    args=parser.parse_args()
    data=extract(args.pdf)
    args.saida.mkdir(parents=True,exist_ok=True)
    (args.saida/"extracao.json").write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding="utf-8")
    with (args.saida/"precos.csv").open("w",encoding="utf-8-sig",newline="") as f:
        writer=csv.DictWriter(f,fieldnames=list(data["registros"][0]),delimiter=";");writer.writeheader()
        for r in data["registros"]:
            row=r.copy()
            row["preco"]="" if r["preco"] is None else f"{r['preco']:.2f}".replace(".",",")
            writer.writerow(row)
    print(json.dumps(data["resumo"],ensure_ascii=False,indent=2))
if __name__=="__main__": main()
