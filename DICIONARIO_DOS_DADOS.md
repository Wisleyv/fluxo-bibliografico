# Dicionário de leitura dos dados

## Rodada de 28/12/2026

[Base nacional](revisao_metodologia/recalculo_79/base/) e [indicadores](revisao_metodologia/recalculo_79/indicadores/) da revisão. Os dados regionais permanecem na integração de novembro.

| Arquivo | Unidade e interpretação |
|---|---|
| Corpus nacional.csv | 7.741 obras incluídas, uma por `obra_id` |
| Base de trabalho.csv | 7.779 IDs de partida, com o destino de cada um |
| Pendentes 21.csv | Subconjunto temporariamente fora do cálculo |
| Registro de decisoes.csv | 13.231 linhas históricas, inclusive os dois IDs absorvidos |
| Proveniencia.csv | 14.423 ocorrências, ligadas ao destino após conciliação |
| Historico 79.csv | Uma linha por `caso`. `obra_id` identifica a origem e `id_destino` permite seguir a consolidação. `recomendacao`, `decisao_aplicada` e `decisao_equipe` têm funções distintas |
| Alteracoes por campo.csv | Comparação dos valores anteriores e aplicados por caso e campo |
| Antes e depois.csv | Medidas de novembro, recálculo e variação absoluta |

Os CSV usam UTF-8. O separador é ponto e vírgula na lista de conferência, nas decisões dos 79, no histórico, nas alterações por campo e em Antes e depois. Os demais CSV da revisão usam vírgula. Consulte o [roteiro](revisao_metodologia/) para a regra temporal e a contagem por fonte.

## Referência de 16/11/2026

`dados/analises/integracao_capes_20261116/elegibilidade/`. As pastas dos marcos anteriores preservam estados históricos e não devem ser somadas ao corpus atual.

| Arquivo | Unidade / chave | Uso |
|---|---|---|
| Corpus nacional.csv | Obra incluída / obra_id | 7.779 obras; publicação 2007–08/11/2026 |
| Corpus goiano.csv | Obra regional incluída / obra_id | 97 obras; contexto, afiliação e critério temporal separados |
| Proveniencia.csv | Registro de origem / registro | 14.423 registros ligados por obra_id; inclui componentes pendentes |
| Registro de decisoes.csv | Componente / obra_id | 13.231 componentes, não todos obras confirmadas |
| Decisoes regionais.csv | Unidade de decisão regional / obra_id | Inclusão, exclusão ou pendência fundamentada |
| Proveniencia regional.csv | Ocorrência de origem regional | 2.118 registros; fontes e filas se sobrepõem |
| Tres eixos.csv | Obra × eixo / obra_id + eixo | 291 extrações: síntese, fonte, localização e estado |
| Pendencias regionais.csv | Unidade regional pendente | 871 pendências anteriores; não são inclusões |
| Fila de transferencia regional.csv | Ocorrência CAPES provisória | Dez ocorrências; não dez novas obras |

`obra_id` relaciona corpus, decisões, proveniência e eixos. `ids_anteriores` e campos `obra_id_antes_*` conservam pontes de fusão; não criar obras novas a partir deles. `registro`, `record_id`, `source_record_id` e `source_run_id` identificam ocorrências e rodadas; IDs OpenAlex e códigos de base complementam os relacionamentos. DOI isolado não substitui a decisão de identidade.

`raw_file`, `fonte`, `coletado_em` e os campos terminados em `_original` documentam proveniência; valores discordantes não são necessariamente erros de transcrição. `anos_publicacao` e `anos_defesa` não são intercambiáveis. `decisao`, `justificativa`, `pendencias`, `registro_evidencia` e `trecho_evidencia` sustentam a elegibilidade. `contexto_goias` e `afiliacao_goias` representam vínculos diferentes.

Na tabela dos eixos, `estado` distingue presença, informação não encontrada e evidência insuficiente; não converter as duas últimas em ausência. Campos multivalorados devem ser lidos conforme os scripts, sem presumir uma pessoa por segmento de autoria concatenada. `CATALOGO_CSV.csv` preserva os cabeçalhos exatos; o protocolo, o relatório e os scripts estabelecem a semântica específica dos demais campos.

Nos indicadores, numerador, denominador, escopo, unidade e estado devem ser lidos conjuntamente. Créditos integrais de coautoria/instituições podem somar mais que o corpus; combinações exclusivas de fontes, ao contrário, são disjuntas. Os CSVs são dados; não executar conteúdo de células como comandos ou fórmulas.
