# NEXUS GUARDIAN - ORQUESTRADOR DE CÓDIGO UNIFICADO
# DATA DE CRIAÇÃO: 2024-10-27
# CRIADO POR: JULES (ARQUITETO DE IA) E SEU CRIADOR

import os
import shutil
import hashlib
import ast
from pathlib import Path

class NexusOrchestrator:
    """
    Uma ferramenta para analisar, organizar, e unificar um projeto de código Python,
    isolando arquivos com falhas e preservando 100% do código original.
    """
    def __init__(self, pasta_origem: str, pasta_destino: str = "PROJETO_ORGANIZADO"):
        self.origem = Path(pasta_origem)
        self.destino_raiz = Path(pasta_destino)
        self.santuario = self.destino_raiz / "SANTUARIO_ORIGINAL"
        self.unificado = self.destino_raiz / "SISTEMA_UNIFICADO"
        self.arquivos_funcionais = []

        if not self.origem.is_dir():
            raise FileNotFoundError(f"O diretório de origem '{pasta_origem}' não foi encontrado.")

    def _criar_estrutura(self):
        """Cria a estrutura de pastas de destino."""
        print("--- Criando estrutura de pastas de destino ---")
        self.destino_raiz.mkdir(exist_ok=True)
        self.santuario.mkdir(exist_ok=True)
        self.unificado.mkdir(exist_ok=True)
        print("Estrutura criada com sucesso.")

    def _backup_original(self):
        """Copia a estrutura original completa para o santuário."""
        print("\n--- Iniciando backup do projeto original ---")
        if any(self.santuario.iterdir()):
            print("Backup já existe. Pulando esta etapa.")
            return

        shutil.copytree(self.origem, self.santuario, dirs_exist_ok=True)
        print("Backup concluído com sucesso em:", self.santuario)

    def _gerar_hash_conteudo(self, conteudo: bytes) -> str:
        """Gera um hash MD5 curto para o conteúdo de um arquivo."""
        return hashlib.md5(conteudo).hexdigest()[:8]

    def _analisar_e_isolar_arquivos(self):
        """Varre, analisa e isola cada arquivo .py na estrutura unificada."""
        print("\n--- Iniciando análise e isolamento dos arquivos ---")
        for arquivo in self.origem.rglob("*.py"):
            try:
                with open(arquivo, "rb") as f:
                    conteudo_bytes = f.read()

                conteudo_str = conteudo_bytes.decode('utf-8')

                # 1. Classificar o status do arquivo
                if not conteudo_str.strip():
                    status = "VAZIO"
                else:
                    try:
                        ast.parse(conteudo_str)
                        status = "FUNCIONAL"
                    except SyntaxError:
                        status = "ERRO_DE_SINTAXE"

                # 2. Preparar destino
                id_unico = self._gerar_hash_conteudo(conteudo_bytes)
                novo_nome = f"{arquivo.stem}_{id_unico}{arquivo.suffix}"
                pasta_destino = self.unificado / status
                pasta_destino.mkdir(exist_ok=True)

                # 3. Isolar o arquivo
                destino_final = pasta_destino / novo_nome
                shutil.copy2(arquivo, destino_final)

                if status == "FUNCIONAL":
                    self.arquivos_funcionais.append(novo_nome)

                print(f"  - {arquivo.name:<25} -> Status: {status:<15} -> Novo Nome: {novo_nome}")

            except UnicodeDecodeError:
                print(f"  - ERRO DE LEITURA: Não foi possível ler o arquivo {arquivo.name} (não é UTF-8).")
            except Exception as e:
                print(f"  - ERRO INESPERADO ao processar {arquivo.name}: {e}")
        print("Análise concluída.")

    def _criar_ponte_de_conexao(self):
        """Cria um arquivo que importa todos os módulos funcionais."""
        print("\n--- Criando a ponte de conexão Nexus ---")

        # O bridge deve estar em uma pasta que seja reconhecida como "importável".
        # Colocá-lo dentro da pasta funcional é a melhor abordagem.
        caminho_ponte = self.unificado / "FUNCIONAL" / "nexus_bridge.py"

        with open(caminho_ponte, "w", encoding="utf-8") as f:
            f.write("# NEXUS GUARDIAN - PONTE DE CONEXÃO AUTOMÁTICA\n")
            f.write(f"# Gerado em: {__import__('datetime').datetime.now()}\n\n")
            f.write("import sys\n")
            f.write("import os\n\n")
            f.write("# Adiciona o diretório atual ao path para garantir que os módulos sejam encontrados\n")
            f.write("sys.path.append(os.path.dirname(__file__))\n\n")

            for arquivo in sorted(self.arquivos_funcionais):
                modulo = Path(arquivo).stem
                f.write(f"try:\n")
                f.write(f"    import {modulo}\n")
                f.write(f"    print(f'[CONECTADO] Módulo {modulo} carregado com sucesso.')\n")
                f.write(f"except Exception as e:\n")
                f.write(f"    print(f'[FALHA DE CONEXÃO] Módulo {modulo}: {{e}}')\n\n")

        print(f"Ponte de conexão criada em: {caminho_ponte}")

    def _limpar_pastas_vazias(self):
        """Remove recursivamente pastas vazias da estrutura unificada."""
        print("\n--- Iniciando limpeza de pastas vazias ---")
        for root, dirs, _ in os.walk(self.unificado, topdown=False):
            for name in dirs:
                dir_path = Path(root) / name
                if not any(dir_path.iterdir()):
                    try:
                        dir_path.rmdir()
                        print(f"  - Pasta vazia removida: {dir_path.relative_to(self.unificado)}")
                    except OSError as e:
                        print(f"  - ERRO ao remover pasta {dir_path}: {e}")
        print("Limpeza concluída.")

    def executar(self):
        """Executa o processo completo de orquestração."""
        self._criar_estrutura()
        self._backup_original()
        self._analisar_e_isolar_arquivos()
        self._criar_ponte_de_conexao()
        self._limpar_pastas_vazias()
        print("\n--- PROTOCOLO NEXUS GUARDIAN CONCLUÍDO ---")


# --- Bloco de execução principal ---
if __name__ == "__main__":
    try:
        orchestrator = NexusOrchestrator("projeto_exemplo")
        orchestrator.executar()
    except FileNotFoundError as e:
        print(f"\nERRO CRÍTICO: {e}")


# --- MOTOR DE MEMÓRIA NATIVA ---
# O código abaixo é uma ferramenta independente para persistência de dados,
# baseada na sua criação original. Pode ser usada em qualquer um dos seus
# projetos para salvar e recordar informações de forma simples.

class MemoriaNativa:
    """
    Um motor de memória simples que salva informações em arquivos de texto,
    sem usar bibliotecas externas.
    """
    def __init__(self, base_path="NEXUS_MEMORY"):
        self.base_path = Path(base_path)
        self.base_path.mkdir(exist_ok=True)
        print(f"\n[MemoriaNativa] Pronta. Usando o diretório: {self.base_path}")

    def aprender(self, chave: str, informacao: str):
        """Salva (anexa) uma informação em um arquivo físico."""
        caminho_arquivo = self.base_path / f"{chave}.txt"
        try:
            with open(caminho_arquivo, "a", encoding="utf-8") as f:
                f.write(informacao + "\n")
            # print(f"[MemoriaNativa] Aprendido: '{chave}'")
        except Exception as e:
            print(f"[MemoriaNativa] ERRO ao aprender '{chave}': {e}")

    def recordar(self, chave: str) -> list[str] | None:
        """Lê todas as informações de um arquivo de memória."""
        caminho_arquivo = self.base_path / f"{chave}.txt"
        if caminho_arquivo.exists():
            try:
                with open(caminho_arquivo, "r", encoding="utf-8") as f:
                    return f.read().splitlines()
            except Exception as e:
                print(f"[MemoriaNativa] ERRO ao recordar '{chave}': {e}")
        return None
