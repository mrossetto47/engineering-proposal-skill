
"""
Verifica campos de preenchimento remanescentes em minutas Markdown.

O script identifica os placeholders definidos no modelo de proposta
e verifica se algum deles permanece na minuta elaborada.

Códigos de saída:
    0 - Nenhum campo original encontrado.
    1 - Um ou mais campos encontrados.
    2 - Erro durante a verificação.
"""

# Módulos da biblioteca padrão do Python.
import argparse  # Processamento de argumentos da linha de comando.
import re        # Busca de padrões por expressões regulares.
import sys       # Códigos de saída e mensagens de erro.
from pathlib import Path  # Manipulação de caminhos e arquivos.


def extrair_campos(texto_modelo):
    """Extrai os placeholders definidos na estrutura do template."""

    # Transforma o texto em uma lista de linhas.
    linhas = texto_modelo.splitlines()

    # Localiza o separador que antecede a estrutura do modelo.
    try:
        inicio = next(
            i for i, linha in enumerate(linhas)
            if linha.strip() == "---"
        ) + 1
    except StopIteration:
        raise ValueError(
            "Separador da estrutura do modelo não encontrado."
        )

    # Define o padrão para reconhecer campos entre colchetes.
    padrao = re.compile(r"\[[^\[\]\r\n]+\]")

    # Armazena os campos encontrados, sem duplicações.
    campos = []

    # Percorre apenas as linhas posteriores ao separador.
    for linha in linhas[inicio:]:
        for campo in padrao.findall(linha):
            if campo not in campos:
                campos.append(campo)

    # Verifica se o modelo possui campos de preenchimento.
    if not campos:
        raise ValueError(
            "Nenhum campo de preenchimento encontrado no modelo."
        )

    return campos


def verificar_campos(texto_minuta, campos):
    """Identifica os campos originais que permanecem na minuta."""

    # Cada ocorrência será armazenada com o número da linha
    # e o texto do placeholder encontrado.
    ocorrencias = []

    # Percorre as linhas da minuta, numerando-as a partir de 1.
    for numero, linha in enumerate(texto_minuta.splitlines(), start=1):

        # Compara cada linha com os placeholders extraídos do modelo.
        for campo in campos:

            # A busca é literal: não envolve interpretação semântica.
            if campo in linha:
                ocorrencias.append((numero, campo))

    return ocorrencias


def main():
    """Coordena a leitura dos arquivos e a execução da verificação."""

    # Configura a interface de linha de comando.
    parser = argparse.ArgumentParser(
        description="Verifica campos de preenchimento remanescentes."
    )

    # Define um argumento obrigatório: o caminho da minuta.
    # O tipo Path facilita sua manipulação como caminho de arquivo.
    parser.add_argument(
        "minuta",
        type=Path,
        help="Caminho do arquivo Markdown a verificar."
    )

    # Interpreta os argumentos fornecidos pelo usuário ou pelo agente.
    args = parser.parse_args()

    # Localiza o template a partir do diretório do próprio script.
    #
    # __file__   -> caminho do script atual.
    # parents[1] -> raiz da skill, acima da pasta scripts.
    #
    # Isso evita depender de caminhos absolutos específicos
    # de um computador ou do diretório atual do terminal.
    modelo = (
        Path(__file__).resolve().parents[1]
        / "assets"
        / "modelo-proposta.md"
    )

    try:
        # Lê os arquivos sem modificá-los.
        # utf-8-sig aceita UTF-8 com ou sem o marcador BOM.
        texto_modelo = modelo.read_text(encoding="utf-8-sig")
        texto_minuta = args.minuta.read_text(encoding="utf-8-sig")

        # Extrai os campos do template e procura suas ocorrências
        # na minuta, mantendo as duas operações independentes.
        campos = extrair_campos(texto_modelo)
        ocorrencias = verificar_campos(texto_minuta, campos)

    # Trata erros de acesso aos arquivos, codificação ou estrutura
    # do modelo, evitando interpretar uma falha como sucesso.
    except (OSError, UnicodeError, ValueError) as erro:
        print(f"Erro na verificação: {erro}", file=sys.stderr)
        return 2

    # Informa quantos campos distintos foram extraídos do template.
    print(f"Campos monitorados: {len(campos)}")

    # Se houver ocorrências, apresenta os campos encontrados
    # e suas respectivas posições na minuta.
    if ocorrencias:
        print("Campos de preenchimento remanescentes:")

        for numero, campo in ocorrencias:
            print(f"Linha {numero}: {campo}")

        return 1

    # Nenhum dos placeholders monitorados foi encontrado.
    # Isso não representa uma validação técnica da proposta.
    print("Nenhum campo original do modelo foi encontrado.")
    return 0


# Executa a função principal apenas quando o arquivo é chamado
# diretamente como script, e não quando é importado como módulo.
#
# Essa separação permite importar e testar as funções futuramente.
if __name__ == "__main__":
    sys.exit(main())
