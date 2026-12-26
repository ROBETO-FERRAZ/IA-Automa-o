IA & AUTOMAÇÃO

# Automação de Tabela de Preços através de extração de dados de PDF.

Discovery de processos — Automação de tabelas de preços com IA
1. Objetivo do Discovery
Mapear detalhadamente o processo atual (AS-IS) de recebimento, interpretação, conferência, digitação e atualização das tabelas de preços dos fornecedores, identificando oportunidades de automação com Inteligência Artificial.

O Discovery deverá responder às seguintes questões:
- Como o processo funciona atualmente?
- Quais áreas e profissionais estão envolvidos?
- Quais são as atividades manuais e os gargalos operacionais?
- Quais são as regras de negócio e suas exceções?
- Qual é o custo operacional do processo atual?
- Quais atividades podem ser automatizadas?
- Quais atividades necessitam de intervenção humana?
2. Quem entrevistar
2.1. Mapeamento dos stakeholders
Área	Profissional	Objetivo da entrevista	Prioridade
Compras	Gerente de Compras	Entender a gestão dos fornecedores	Alta
Compras	Comprador	Mapear o recebimento das tabelas	Alta
Cadastro	Analista de Cadastro	Identificar atividades manuais e dificuldades	Crítica
Cadastro	Supervisor de Cadastro	Compreender os controles operacionais	Alta
Pricing	Analista de Precificação	Levantar regras de preços e exceções	Crítica
Comercial	Gerente Comercial	Avaliar impactos nas vendas	Alta
Financeiro	Controller	Identificar custos e impactos financeiros	Alta
Fiscal	Analista Fiscal	Compreender regras tributárias	Alta
Tecnologia	Arquiteto de Soluções	Definir a arquitetura tecnológica	Alta
Tecnologia	Especialista ERP	Identificar possibilidades de integração	Crítica
Segurança	Analista de Segurança	Avaliar proteção e governança dos dados	Média
Qualidade	Analista de QA	Definir critérios de validação	Alta
Operações	Gestor do Processo	Definir indicadores e metas	Crítica
3. Roteiro detalhado das entrevistas
3.1. Área de Compras
Objetivo: compreender a origem e o recebimento das informações.
- Quantos fornecedores estão ativos?
- Quantas tabelas de preços são recebidas mensalmente?
- Por quais canais os documentos são recebidos?
- Existe um formato padronizado?
- Os fornecedores enviam tabelas completas ou apenas atualizações?
- Como são identificadas as versões dos documentos?
- Como são comunicadas as correções de preços?
- Como são tratadas as divergências com os fornecedores?
- Existe um prazo acordado para atualização dos preços?
Evidências solicitadas: PDFs históricos, e-mails de fornecedores, registros de correções e relação de fornecedores ativos.
3.2. Área de Cadastro de Produtos
Objetivo: compreender a execução operacional do processo manual.
- Como é realizada a leitura das tabelas?
- Quais informações são digitadas no sistema?
- Quanto tempo é necessário para cadastrar uma tabela?
- Quantas pessoas executam essa atividade?
- Quais formatos de PDF apresentam maior dificuldade?
- Como são identificados os códigos dos produtos?
- Como são cadastradas as variações de tecidos, materiais e acabamentos?
- Quais são os erros mais frequentes?
- Existe dupla conferência?
- Como são tratados os produtos sem preço informado?
- Como são identificados produtos descontinuados?
- Existe algum controle de produtividade?
Evidências solicitadas: procedimentos operacionais, demonstração prática do cadastro, registros de erros, planilhas de controle e amostras de cadastros.
3.3. Área de Pricing — Precificação
Objetivo: identificar as regras de negócio que deverão ser implementadas na solução.
- Como são definidos os preços de venda?
- Existem margens diferentes por fornecedor ou categoria?
- Como são tratados aumentos e reduções de preço?
- Qual é a tolerância para variações de preço?
- Como são controladas as vigências?
- Como são tratados preços promocionais?
- Uma promoção pode possuir data de início e término?
- Quais divergências devem bloquear automaticamente o cadastro?
- Quem possui autoridade para aprovar uma exceção?
- Como são tratadas erratas enviadas pelos fornecedores?
Evidências solicitadas: políticas de precificação, tabelas anteriores, regras de margem, critérios de aprovação e histórico de alterações.
3.4. Área Comercial
Objetivo: avaliar os impactos do processo sobre as vendas.
- A demora na atualização de preços compromete as vendas?
- Existem vendas realizadas com preços desatualizados?
- Qual é o impacto comercial de um preço incorreto?
- Com que frequência ocorrem reclamações?
- Existe perda de margem devido a erros de cadastro?
- Qual seria o prazo ideal de disponibilização dos novos preços?
3.5. Áreas Financeira e Fiscal
Objetivo: compreender os impactos financeiros e tributários.
- Os preços recebidos incluem impostos?
- Como são tratados o IPI, frete e descontos?
- Qual é o custo mensal da operação manual?
- Qual é o custo médio da hora dos profissionais envolvidos?
- Existem perdas financeiras decorrentes de preços incorretos?
- Como são contabilizados os custos de retrabalho?
- Quais regras financeiras precisam ser validadas?
3.6. Área de Tecnologia e ERP
Objetivo: avaliar a viabilidade técnica da automação.
- Qual ERP é utilizado atualmente?
- O sistema disponibiliza APIs de integração?
- Existe funcionalidade para importação de planilhas?
- Quais campos são obrigatórios no cadastro?
- Qual é a chave única de identificação de um produto?
- Como são controladas as duplicidades?
- Existe ambiente de homologação?
- Como são registrados os logs de alterações?
- Existe possibilidade de reversão de uma atualização incorreta?
- Qual infraestrutura está disponível para processamento de documentos com IA?
3.7. Segurança da Informação
Objetivo: identificar requisitos de segurança e governança.
- As tabelas de fornecedores possuem informações confidenciais?
- É permitido processar documentos em serviços externos de IA?
- Quais profissionais podem acessar as tabelas?
- Como deve ser realizado o armazenamento dos documentos?
- Qual é a política de retenção das informações?
- Quais registros de auditoria são obrigatórios?
3.8. Área de Qualidade — QA
Objetivo: estabelecer os critérios de aceitação da solução.
- Quais cenários precisam ser testados?
- Qual é a precisão mínima aceitável da extração?
- Como será validada a integridade dos dados?
- Quais erros são considerados críticos?
- Como serão testados documentos digitalizados?
- Como validar preços promocionais, erratas e vigências?
- Como garantir que nenhum preço incorreto seja publicado?
3.9. Gestor do Processo
Objetivo: identificar os resultados esperados pelo negócio.
- Quais são os principais gargalos?
- Qual é o SLA atual do processo?
- Qual é o SLA desejado?
- Existe uma meta de redução de custos?
- Existe uma meta de produtividade?
- Quais riscos operacionais são aceitáveis?
- Quem será responsável pela aprovação final?
- Quais indicadores determinarão o sucesso da solução?
4. O que medir durante o Discovery
4.1. Indicadores operacionais
Indicador	Unidade	Forma de medição
Fornecedores ativos	Quantidade	Cadastro de fornecedores
Tabelas recebidas	PDFs/mês	Histórico de recebimento
Formatos diferentes	Quantidade	Classificação dos layouts
Volume de páginas	Páginas/mês	Contagem dos documentos
Produtos processados	Produtos/mês	Consulta ao cadastro
Variações processadas	Registros/mês	Contagem das variações
PDFs digitalizados	Percentual	Classificação dos arquivos
Recursos humanos envolvidos	Pessoas	Entrevistas com gestores
4.2. Indicadores de produtividade
Indicador	Unidade
Tempo de recebimento e identificação	Minutos/PDF
Tempo de leitura e interpretação	Minutos/PDF
Tempo de digitação	Minutos/PDF
Tempo de conferência	Minutos/PDF
Tempo de correção	Minutos/PDF
Tempo de importação no ERP	Minutos/PDF
Tempo total de processamento	Horas/PDF
Capacidade operacional	Registros/hora
Tempo de espera entre etapas	Horas
4.3. Indicadores de qualidade
Indicador	Fórmula
Precisão dos preços	Preços corretos ÷ preços auditados × 100
Taxa de erros	Registros incorretos ÷ registros processados × 100
Taxa de retrabalho	Registros corrigidos ÷ registros processados × 100
Cobertura de extração	Registros extraídos ÷ registros esperados × 100
Taxa de duplicidade	Registros duplicados ÷ registros processados × 100
Taxa de exceções	Registros sinalizados ÷ registros extraídos × 100
Cumprimento do SLA	Tabelas concluídas no prazo ÷ tabelas recebidas × 100
4.4. Indicadores financeiros
Indicador	Forma de cálculo
Custo da mão de obra	Horas trabalhadas × custo/hora
Custo por documento	Custo total ÷ documentos processados
Custo do retrabalho	Horas de correção × custo/hora
Perdas financeiras	Impacto de erros de precificação comprovados
Custo da automação	Infraestrutura + licenças + processamento + manutenção
Economia mensal líquida	Custo atual − custo futuro
Payback	Investimento inicial ÷ economia mensal líquida
5. Mapeamento do processo atual — AS-IS
1. Recebimento da tabela PDF
   Medir: volume, frequência e canais de recebimento.
2. Identificação do fornecedor e da versão
   Medir: tempo e divergências de versão.
3. Leitura e interpretação manual
   Medir: tempo de leitura e complexidade do layout.
4. Digitação dos produtos, variações e preços
   Medir: produtividade e quantidade de erros.
5. Conferência das informações
   Medir: tempo de validação e divergências encontradas.
6. Correção de inconsistências
   Medir: esforço de retrabalho e tempo de resolução.
7. Atualização no ERP
   Medir: tempo de atualização, falhas e cumprimento do SLA.
