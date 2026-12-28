# Revisão documental do PIBID · 28 de dezembro de 2026

A análise nacional utiliza **7.741 obras**. O recálculo parte da [integração CAPES de 16/11](<../dados/entregas/marco5_capes_20261116/Relatorio metodologico.md>) e mantém o intervalo de publicação de 01/01/2007 a 08/11/2026. A consulta aos originais serviu à conferência dos registros selecionados. Não houve nova busca bibliográfica geral.

[Resultados e pendências](<recalculo_79/Resultados e pendencias.md>) · [Antes e depois](<recalculo_79/indicadores/Antes e depois.csv>) · [Corpus analítico](<recalculo_79/base/Corpus nacional.csv>) · [Tabelas](recalculo_79/indicadores/)

## Como foram selecionados os casos

Na base de novembro, o fundamento temático registrado era o título em 5.200 inclusões, um segmento de resumo em 2.442 e leitura anterior em 137. O [código de fechamento](../scripts/fechar_marco2.py) combina expressões regulares em texto normalizado com decisões anteriores. Um segmento de resumo precisa alcançar 14 tokens e satisfazer padrões de programa, ação, educação e descrição de estudo. Um resultado positivo ainda pode refletir metadados atribuídos à obra errada.

A [lista de conferência](casos_para_conferencia.csv) reúne 77 obras em 17 grupos com igualdade literal de `trecho_evidencia` entre as inclusões fundamentadas em resumo e as duas obras datadas de 2007. A seleção foi dirigida. A proporção de inconsistências nesses casos não permite estimar uma taxa de erro para o conjunto.

As [79 fichas](validacao_79/Validacao_documental_79.md) documentam fontes, acesso, localização e critérios. Houve acesso ao texto publicado correspondente a 75 registros. Para 52 e 53, a evidência se limita aos resumos e depósitos. Para 64 e 76, há fontes relacionadas. A decisão considerou o objeto do texto, a identidade bibliográfica e as datas. Uma bolsa no currículo ou um agradecimento isolado não comprovam pertinência.

| Destino dos 79 casos | Registros | Efeito no cálculo |
|---|---:|---|
| Mantidos, inclusive com correções | 41 | Somam-se às 7.700 obras fora da seleção |
| Excluídos por tema | 15 | O caso 47 também antecede o corte inicial |
| Incorporados a outra obra | 2 | 39 → 38 e 72 → 73, com preservação das ocorrências |
| Aguardando decisão ou evidência | 21 | 12 deliberações, sete datas e dois originais |

O [histórico](<recalculo_79/Historico 79.csv>) diferencia recomendações, tratamento aplicado e decisão da equipe. O [registro de alterações](<recalculo_79/Alteracoes por campo.csv>) permite conferir cada mudança. A rodada conserva as 14.423 ocorrências e as 13.231 linhas de decisão históricas. As 21 [pendências novas](<recalculo_79/base/Pendentes 21.csv>) saíram temporariamente das inclusões de novembro e são distintas dos 286 casos de identidade pendente e das 5.166 outras pendências anteriores.

## Como interpretar os resultados

- **Série temporal.** Os casos 78 e 79 passam de 2007 para 2016. Sai o caso 47, antes atribuído a 2009. A [série](<recalculo_79/indicadores/Evolucao nacional.csv>) começa a registrar obras em 2010. São 7.739 anos unívocos e dois casos na linha residual. O caso 2022/2025 integra o intervalo comum uma vez, resultando em 3.427 + 1 = 3.428. O ano de 2026 é parcial.
- **Autoria.** O cálculo corrige assinaturas e funções sem alterar os registros brutos. Dos 24.047 créditos pessoais, 962 dependem de nome normalizado. Os pesos fracionários distribuem uma unidade por obra entre as identidades observadas de cada classe.
- **Goiás.** Há afiliação goiana identificada em 196/7.741 obras (2,53%) e em 67/3.428 (1,95%) a partir de 2020. A classificação usa variantes de nomes institucionais e vínculos afirmativos da revisão regional. A cobertura incompleta impede estimar a participação total. A revisão regional mantém 97 obras, 78 correspondências nacionais e 291 extrações.
- **Fontes.** O [controle por fonte](<recalculo_79/indicadores/Controle de fontes.csv>) separa ocorrências de obras incluídas. As proveniências se sobrepõem. O Portal CAPES passa de 571 para 570 obras na união das rodadas. A contagem de 778 ocorrências permanece igual.

## Reproduzir o recálculo

Em uma cópia do repositório na revisão desejada, abra o PowerShell na raiz. Use Python com ambiente virtual e as dependências do projeto. O script original recomenda 3.11 ou superior. Esta conferência também usou Python 3.10.11 e openpyxl 3.1.5. Os dois grandes CSV externos, o Excel e novas consultas às APIs são dispensáveis para esta etapa.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-marco5.txt
.\.venv\Scripts\python.exe revisao_metodologia/recalculo_79/recalcular.py reproducao_79
if ($LASTEXITCODE -ne 0) { throw "O recálculo falhou. Confira os insumos e o nome da pasta de saída." }
$base = (Resolve-Path revisao_metodologia/recalculo_79).Path
$nova = (Resolve-Path revisao_metodologia/reproducao_79).Path
$arquivos = Get-ChildItem -LiteralPath $base -Recurse -File -Filter *.csv
foreach ($arquivo in $arquivos) {
    $copia = Join-Path $nova $arquivo.FullName.Substring($base.Length + 1)
    if ((Get-FileHash -LiteralPath $arquivo.FullName).Hash -ne (Get-FileHash -LiteralPath $copia -ErrorAction Stop).Hash) {
        throw "Divergência em $copia"
    }
}
"CSV idênticos aos publicados: $($arquivos.Count)"
```

Use um nome de saída inexistente e mantenha as asserções do Python ativas. Para repetir, mude o nome nos dois comandos correspondentes. Se faltar um insumo, confira se a cópia contém as 125 páginas em `dados/brutos/openalex/busca-restrita-20261115` e a integração de novembro. O [manifesto](recalculo_79/Manifesto.json) identifica os insumos e o motor. A [auditoria](recalculo_79/indicadores/Auditoria.json) inclui caminhos que variam com o destino. Os CSV são a referência para a comparação em Windows.

## Contribuir com evidências

Identifique o número do caso e o `obra_id`. Informe referência estável, página ou seção, evidência observada e efeito proposto sobre pertinência, identidade, autoria ou data. Para propor mudanças, abra uma discussão por issue ou envie um pull request com a justificativa e a comparação dos indicadores. Preserve os arquivos de origem e as decisões históricas.

O [script](recalculo_79/recalcular.py) reproduz as [decisões arquivadas](validacao_79/Decisoes_79.csv) e correções específicas codificadas para esta rodada. Preencher o histórico de saída não altera o processamento. A incorporação de novas decisões requer uma rodada versionada com responsável, data, justificativa, atualização das regras e nova conferência dos resultados. O recálculo não implica homologação das interpretações pela equipe.
