# Histórico de versões

## Atualização automática de 2027-01-02

- **Normas novas do BCB e do CMN num resumo por rodada:** as que não dão sinal de interessar ao acervo viram uma lista no pedido da rodada, e as que pedem decisão vão juntas num segundo pedido. Antes, cada norma abria um pedido. Aplicada às rodadas de 2026-11-05 a 2026-12-31, a regra põe 61 das 78 normas na lista e deixa 17 para decidir, entre elas as 12 que entraram no acervo.
- **Norma alterada citada no plural:** a detecção passa a ler listas como "as Resoluções BCB ns. 352, de 23 de novembro de 2023, e 15, de 17 de setembro de 2020" e deixa de confundir Resolução Conjunta com resolução do CMN.
- **Notícias de julgamento da CVM:** a detecção volta a ler a lista de notícias, que a CVM passou a montar no navegador em 2026-12-10, pelo endereço de dados que a própria página usa. Das 158 notícias de julgamento de 2022 a outubro de 2026 lidas no site antigo, 156 aparecem no novo com a mesma data, o mesmo título e a mesma etiqueta; as outras 2 são balanços estatísticos.
- **Relatório e votos dos processos sancionadores:** os PDFs ligados na notícia passam a entrar no texto do julgado. Antes, a atualização automática lia a notícia, mas só convertia o extrato.
- **Processo sancionador sem decisão confirmada:** sem o extrato oficial (a sessão pode ter sido suspensa por vista), ou com voto que a CVM avisou que ainda vai publicar, o julgado espera até 90 dias antes de entrar.

## Dados de 2027-01-01

- Dados até 2027-01-01: 646 atos, 15051 julgados.
- Versões: `normas` 2.0.1.
- **CVM:** Resoluções 247, 250, 251, 252 e 254 aplicadas às normas que alteram (9, 17, 19, 60, 80, 86, 160 e 175). A 252 (em vigor em 2027-01-04) e a 254 ainda não têm consolidado da CVM: foram conferidas só contra o texto do ato. Entra o Ofício-Circular CVM/SSE 04/2026.
- **Imposto em títulos isentos:** entra a Lei nº 15.588/2026 (arts. 36 a 38), que tributa em 5% o rendimento de CRI, CRA, LCI, LCA e LIG desde 2027-01-01. As Leis nº 11.033 e 8.668 trazem o aviso, porque a página do Planalto ainda mostra a regra anterior.
- **BCB e CMN:** entram a Resolução Conjunta 22, as Resoluções BCB 609, CMN 5.350 e CMN 5.004 e a Instrução Normativa BCB 800.
- **ANBIMA e B3:** 10 documentos da ANBIMA (nove em vigor a partir de 2027-01-04) e 7 da B3, nas versões de novembro de 2026.
- **Atualização automática:** versão nova de documento da B3, mudança de lei e processo sancionador que só tem o extrato de julgamento deixam de parar na revisão manual.

## 2.0.0 (não lançada)

Mudança de estrutura: um único plugin, `normas`, com normas e julgados. Quem tinha os plugins `julgados-*` precisa removê-los (instruções abaixo).

- **Plugin único:** `normas` passa à versão 2.0.0 e cobre normas e julgados. A skill `consultar-julgados` some; o `SKILL.md` de `consultar-normas` junta as duas, com o fluxo de julgados descrito abaixo.
- **Acervo dentro da skill:** as normas passam de `plugins/normas/normas/` para `plugins/normas/skills/consultar-normas/normas/`. Motivo: num teste no claude.ai, o plugin foi montado só com a pasta da skill, sem o acervo que ficava ao lado dela, e o Claude não achou nada e foi buscar na web. Os caminhos do `SKILL.md` são relativos à pasta da skill (sem `${CLAUDE_PLUGIN_ROOT}`).
- **Julgados em fichas:** os índices dos julgados passam a um só conjunto em `plugins/normas/skills/consultar-normas/julgados/` (`indice.md`, `indices/` e `fichas/`). A ficha de cada julgado traz id, tipo, processo, data, relator, resultado, ementa, tema, dispositivos citados, um trecho da decisão (até 1.500 caracteres) e o link do texto integral. O formato está no `SPEC.md` (v0.6.0), seção Fichas. Os índices ganham a coluna `Ficha`, com o caminho relativo a `julgados/` da skill.
- **Texto integral fora do plugin:** o texto de cada julgado fica em `julgados/`, na raiz do repositório, e o Claude o lê pelo GitHub. O caminho é estável e declarado no `SPEC.md`: os links das fichas dependem dele.
- **Fluxo de julgados:** o Claude acha o julgado pelos índices, responde pela ficha e, se a pergunta pedir o fundamento do voto ou os fatos, tenta ler o `texto_integral`. No claude.ai, a busca de página só abre link que o usuário colou na conversa ou que veio de uma busca (testado em 2026-11-12); quando recusa, o Claude diz o que a ficha permite afirmar e pede para o usuário colar o link. No Claude Code, o WebFetch abre o link depois do pedido de permissão do próprio Claude Code.
- **Saem do marketplace os 5 plugins `julgados-*`:** `julgados-pas`, `julgados-tc-crsfn`, `julgados-colegiado-2002-2008`, `julgados-colegiado-2009-2015` e `julgados-colegiado-2016-2026`. Quem os tinha: no claude.ai, remova cada um em Personalizar → Plugins; no Claude Code, `/plugin uninstall julgados-pas@normas-mercado-capitais` e o mesmo para os outros quatro. Depois atualize o marketplace e confira se `normas` está na 2.0.0. Não há nada a instalar no lugar.
- **Documentação:** `README.md` (instalação em 3 passos no claude.ai, estrutura do repositório, seção Ficha e texto integral, nota para quem tinha os `julgados-*`), `COMECE-AQUI.md` e `SPEC.md` com os caminhos novos.

## Dados de 2026-11-04 (itens da Fase 5 aplicados em 2026-11-05)

- Dados até 2026-11-04: 635 atos, 14991 julgados; testemunha no texto corrido fora de 21 julgados e índices novos de busca nos julgados.
- Versões: `normas` 1.1.4, `julgados-pas` 0.5.1, `julgados-tc-crsfn` 0.5.2, `julgados-colegiado-2002-2008` 0.5.1, `julgados-colegiado-2009-2015` 0.5.1, `julgados-colegiado-2016-2026` 0.5.2.

## Dados de 2026-11-04 (itens da verificação aplicados em 2026-11-05)

- Dados até 2026-11-04: 635 atos, 14991 julgados; Res. BCB 102 (versão 6) e D3649 do Colegiado.
- Versões: `normas` 1.1.3, `julgados-colegiado-2016-2026` 0.5.1.

## Dados de 2026-11-04

- Dados até 2026-11-04: 635 atos, 14990 julgados.
- Versões: `normas` 1.1.2.

## v1.2.0 (não publicada)

- **Atualização automática quinzenal:** a cada duas semanas (quarta-feira), um processo compara as fontes oficiais (CVM, BCB, Planalto, ANBIMA, B3 e CRSFN) com o acervo e aplica o que mudou, pelos mesmos scripts da construção, com testes e um revisor por IA. Execução perdida roda na primeira oportunidade. Entra sem revisão humana só o que tem conferência independente (conversão por script de fonte oficial, cobertura de pelo menos 99% e testes verdes); texto por OCR, revogação, vigência diferida, norma ou documento novo fora do perímetro, ato que altera norma com histórico e item marcado pelo revisor passam por uma pessoa. Por ora tudo está em período de observação: o processo propõe e uma pessoa aprova.
- **Aviso de ato não aplicado:** entre a publicação de um ato alterador e o consolidado oficial, a norma traz aviso no campo `incerteza` e aparece na lista "Atos publicados ainda não aplicados" do índice.
- **Versões e data de conferência:** a versão de cada plugin sobe quando o conteúdo dele muda, e cada índice traz "Fontes conferidas até AAAA-MM-DD". Defasagem esperada: até cerca de duas semanas.
- **Documentação:** seção "Atualização" no `README.md`, seção "Atualização automática" no `VERIFICACAO.md` e nota sobre a data de conferência no `COMECE-AQUI.md`. As taxas de erro publicadas medem a construção, não cada atualização.
- **Código de Negociação de Instrumentos Financeiros da ANBIMA:** a versão vigente desde 2024-11-01 entra no acervo (a ANBIMA passa a 39 documentos). Faltava desde o inventário da camada 5, que só listou as versões anteriores; achado pela primeira verificação da atualização automática.
- **Regras e Procedimentos do Código de Negociação da ANBIMA:** a versão de 2024 (publicada em 08/10/2024) substitui a de 2021, que seguia no acervo; primeira atualização aplicada pela verificação automática. No bloco Nº 01, o antigo Art. 6º virou §2º do Art. 5º e a ANBIMA não renumerou: o bloco passa do Art. 5º ao 7º, como no PDF.
- **Res. BCB 102 (informações ao FGC):** Tabela II com a redação da Res. BCB nº 572/2026, vigente desde 1º/11/2026 (versão 6 do texto compilado pelo BCB). A atualização automática registra a decisão "HTML, sem PDF na API" quando o BCB não publica PDF da norma; antes, a falta da decisão bloqueava o item.
- **Nome de testemunha no texto corrido:** o nome de pessoa física que aparece no julgado só como testemunha ou informante sai (`[dado pessoal retirado]`) e o papel fica; regra nova no `pii.py` com testes (gatilho testemunha/informante, "oitivas de" no plural com lista de nomes, enumeração contígua com membro já cortado), aplicada na reconversão de 21 julgados da CVM e do CRSFN (27 nomes, 110 ocorrências cortadas). Ficam os co-acusados, as iniciais, o cargo com sigla, o nome de grupo e os administradores ou dirigentes de empresa ou entidade citados nessa função (CEO, presidente, diretor, conselheiro, gerente), mesmo ouvidos como testemunha, em todas as ocorrências do nome. Critério no `SPEC.md`, seção de julgados.
- **Licenças, dados pessoais e retirada:** seção nova no `README.md`. Atos oficiais sem direito autoral (Lei 9.610/98, art. 8º, IV); CC BY 4.0 para o trabalho do repositório; MIT para o código; camada 5 fora de qualquer licença do repositório; política de dado pessoal dos julgados; aviso de que não é aconselhamento jurídico. O parágrafo sobre os PAS de 2022 em diante diz de onde vêm e quantos são.
- **Pedido de retirada:** só pelo formulário `retirada` das issues (`.github/ISSUE_TEMPLATE/retirada.yml`), que aplica o rótulo sozinho e pede para não escrever o dado pessoal na issue. O projeto não tem e-mail de contato. O README da autorregulação aponta para o formulário.
- **Atualização automática com o repositório público:** o job considera só PRs do próprio repositório com branch `auto/*`, e PR de fork não bloqueia item.
- **Proteção do histórico:** `.githooks/pre-push` recusa o envio de branch que contenha commit de uma lista local de histórico retirado (`git config normas.historicoAntigo`); sem a configuração, só avisa. `.gitleaksignore` registra o falso positivo do token público do beacon do Cloudflare numa página da CVM salva como fixture de teste.
- **Busca nos julgados:** `indice.md` com menos de 25 KB; sumário e "Fim do subíndice." nos subíndices; índice por processo (`processo-AAAA.md`) em `julgados-pas` e `julgados-tc-crsfn`; índice por decisão das decisões de 1978 a 2001 (`decisao-antiga-AAAA.md`), sem nome de pessoa física; 5 regras novas na skill `consultar-julgados`. Na rodada de verificação, 3 das 6 perguntas que falhavam passaram a acertar, e os 6 controles se mantiveram (`VERIFICACAO.md`). `scripts/bateria.py` versiona o runner da bateria.
- **Correções:** as da v1.1.1, abaixo, seguem valendo.

## v1.1.1 (2026-11-04)

- **Ofícios SRE com glifo não lido:** 13 Ofícios-Circulares da SRE (2023 e 2024) tinham NUL no lugar de um glifo ("O\x00cios-Circulares", na linha "Referência: Processo nº"), e o grep e o git os tratavam como binários. Reconvertidos da fonte: o glifo, que nem o PDFKit nem o pypdf leem, fica marcado com "�", com aviso no `incerteza`.
- **Pipeline das normas:** a gravação (`texto_vigente.py`, `leis.py`, `fontes_onda.py`, saída do `converter.py`) tira caractere de controle, como nos julgados; o glifo volta quando o pypdf o lê no mesmo trecho. `texto_vigente.py --ids` reconverte só os itens escolhidos.
- **Validador:** reprova caractere de controle em normas, partes, atos alteradores e julgados, com o número de ocorrências.
- **Testemunhas na frase corrida:** o nome das testemunhas em "Na qualidade de testemunhas, assinaram ..." (decisões do Colegiado sobre termo de compromisso) vira `[dado pessoal retirado]`; 186 julgados reconvertidos da fonte, 382 nomes. Novo `scripts/reconverter.py --ids` (ou `--lista`): reconverte por id pelos conversores existentes, separa os ids por conversor, recusa id desconhecido e confere a preservação dos campos extraídos.
- **Versões dos plugins:** `normas` 1.1.1 e `julgados-tc-crsfn` 0.5.1 (julgados reconvertidos sem o nome das testemunhas); os outros quatro `julgados-*` seguem em 0.5.0, sem mudança de conteúdo desde a v1.1.0 (conferido por hash).

## v1.1.0 (2026-11-04)

- **Julgados:** 14.990 julgados em 5 plugins `julgados-*`.
  - 10.501 decisões do Colegiado;
  - 1.714 termos de compromisso;
  - 1.419 PAS;
  - 1.332 acórdãos do CRSFN em recurso de decisão da CVM;
  - 24 arquivos anuais de decisões antigas (1978–2001).
- **Índices:** por ano, por tema e por norma citada, com índice reverso de citações no acervo de normas (`indices/citacoes/`).
- **Extração:** ementa (onde a fonte não traz a sua) e tema por LLM, validados item a item; nome de pessoa fora do frontmatter, dados pessoais retirados do corpo.
- **Varredura do pre-commit:** CPF e RG viram regra fixa; nas pastas de julgados, CNPJ não barra e a lista privada aceita expressões liberadas (linhas com "+").
- **SPEC v0.5.0:** seção Julgados, com frontmatter próprio e listas fechadas de `resultado`.
- **Auditoria dos julgados (Fase 3b):** seis rodadas cegas por amostragem (1.021 itens) com adjudicação contra a fonte; resultado, método e ressalvas em `VERIFICACAO.md`, seção Julgados. Correções no conversor (texto sobreposto, ordem de linha pelo pypdf, OCR de imagem e de faixa, timbre da CVM), no corte de dados pessoais (corte conservador de endereço, e-mail e documento na qualificação; testemunhas) e na regra do resultado do CRSFN; 10 acórdãos duplicados do CRSFN apagados.
- **Bateria v2:** 30 perguntas sobre julgados (`testes/bateria-v2.md`); com os plugins, 24 respostas inteiramente certas, contra 1 sem eles.
- **Resultados e exceções:** `fontes/RESULTADOS.md`, seções Fase 2d e Fase 3b.

## v1.0.0 (2026-10-30)

Primeira versão completa do acervo, ainda em repositório privado.

- **Acervo:** 634 normas em 5 camadas.
  - Camada 1: 155 Resoluções CVM vigentes e 5 Instruções, 38 delas com histórico por ato.
  - Camada 2: 41 Pareceres de Orientação e 179 Ofícios-Circulares desde 2022.
  - Camada 3: 29 leis e decretos.
  - Camada 4: 128 normas do CMN e do BCB.
  - Camada 5: 38 documentos da ANBIMA e 59 da B3.
- **Verificação:** auditoria cega por amostragem nas 5 camadas (`VERIFICACAO.md`).
- **Bateria:** 30 perguntas com gabarito, respondidas com e sem o acervo (`testes/bateria-v1.md`; resultado no README). Foi rodada antes de a skill ganhar a linha dos mapas.
- **Mapas:** CRI, FIDC e FII, em `plugins/normas/normas/mapas/`; a skill os lê nas perguntas por produto.
- **Correções da auditoria:**
  - 26 normas do CMN e do BCB passam a vir do PDF da última versão compilada (antes estavam na redação original);
  - Res. CMN 1.502, alíneas fora de ordem;
  - OC CVM/SMI 2/2023, pela camada de texto do PDF e não por OCR;
  - OC CVM/SIN 6/2023, que estava com o corpo de outro ofício.
- **Ressalvas:** 7 Ofícios-Circulares lidos por OCR; Glossário ANBIMA; Res. CVM 81, art. 45, III (ver `VERIFICACAO.md`).

### Próximo
- A skill acha pior ofícios e documentos da ANBIMA sem artigos (3 erros da bateria). Melhorar a navegação e rodar a bateria de novo.
- Hifenização de fim de linha e cabeçalhos repetidos nos PDFs da ANBIMA e da B3.
- Histórico das leis e de mais resoluções; julgados da CVM.
