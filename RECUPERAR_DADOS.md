# Recuperar os arquivos grandes

> Referência histórica de novembro de 2026. A [revisão documental de dezembro](revisao_metodologia/README.md) apresenta o corpus de 7.741 obras e o procedimento de recálculo.

Release de referência: https://github.com/Wisleyv/fluxo-bibliografico/releases/tag/v0.1.0 . Links diretos dos anexos em `dados_release.json`.

A v0.2.0 reutiliza os dois CSVs da v0.1.0 apenas para o fluxo histórico. Baixe os anexos pelos links de `dados_release.json` e execute o comando abaixo para validar tamanho e SHA-256 antes da restauração.

```powershell
python scripts/recuperar_dados_release.py --pasta-downloads "C:/caminho/dos/downloads"
```

O programa confere tamanho e SHA-256 antes de restaurar os arquivos nos caminhos usados pelos scripts. Se já estiverem presentes e corretos, apenas os confere. Não substitui arquivos existentes com conteúdo diferente. Os nomes dos anexos e destinos estão no manifesto. O comando usa apenas Python e arquivos locais, sem credenciais ou rede.

Após a recuperação, siga `REPRODUZIR_INTEGRACAO_CAPES.md`. O download dos dados e a reprodução integral após publicação ainda precisam ser testados. A inclusão no manifesto não resolve condições de redistribuição das fontes.
