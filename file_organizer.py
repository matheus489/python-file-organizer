#!/usr/bin/env python3
"""
Script de Organização de Arquivos
Monitora uma pasta e move arquivos para subpastas baseado em suas extensões.
"""

import os
import json
import shutil
import logging
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional
import time
import argparse


class FileOrganizer:
    def __init__(self, source_dir: str, config_file: str = "config.json"):
        """
        Inicializa o organizador de arquivos.
        
        Args:
            source_dir: Diretório fonte para monitorar
            config_file: Arquivo de configuração JSON
        """
        self.source_dir = Path(source_dir)
        self.config_file = Path(config_file)
        self.config = self._load_config()
        self._setup_logging()
        
    def _load_config(self) -> Dict:
        """Carrega a configuração do arquivo JSON."""
        if not self.config_file.exists():
            self._create_default_config()
        
        try:
            with open(self.config_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except json.JSONDecodeError as e:
            logging.error(f"Erro ao carregar configuração: {e}")
            return self._get_default_config()
    
    def _create_default_config(self):
        """Cria arquivo de configuração padrão."""
        default_config = self._get_default_config()
        with open(self.config_file, 'w', encoding='utf-8') as f:
            json.dump(default_config, f, indent=4, ensure_ascii=False)
        logging.info(f"Arquivo de configuração criado: {self.config_file}")
    
    def _get_default_config(self) -> Dict:
        """Retorna configuração padrão."""
        return {
            "source_directory": str(self.source_dir),
            "extensions_mapping": {
                "Imagens": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".svg", ".webp"],
                "Documentos": [".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".pages"],
                "Planilhas": [".xls", ".xlsx", ".csv", ".ods", ".numbers"],
                "Apresentações": [".ppt", ".pptx", ".key", ".odp"],
                "Vídeos": [".mp4", ".avi", ".mov", ".wmv", ".flv", ".mkv", ".webm"],
                "Músicas": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma"],
                "Arquivos_Compactados": [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2"],
                "Executáveis": [".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm"],
                "Código": [".py", ".js", ".html", ".css", ".java", ".cpp", ".c", ".php", ".rb", ".go", ".rs"],
                "Outros": []
            },
            "log_file": "file_organizer.log",
            "create_directories": True,
            "move_duplicates": True,
            "backup_before_move": False
        }
    
    def _setup_logging(self):
        """Configura o sistema de logging."""
        log_file = self.config.get("log_file", "file_organizer.log")
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.FileHandler(log_file, encoding='utf-8'),
                logging.StreamHandler()
            ]
        )
    
    def organize_files(self, dry_run: bool = False) -> Dict[str, int]:
        """
        Organiza os arquivos no diretório fonte.
        
        Args:
            dry_run: Se True, apenas simula as operações sem mover arquivos
            
        Returns:
            Dicionário com estatísticas das operações
        """
        if not self.source_dir.exists():
            logging.error(f"Diretório fonte não existe: {self.source_dir}")
            return {}
        
        stats = {
            "total_files": 0,
            "moved_files": 0,
            "skipped_files": 0,
            "errors": 0,
            "categories": {}
        }
        
        extensions_mapping = self.config["extensions_mapping"]
        
        # Criar diretórios se necessário
        if self.config.get("create_directories", True) and not dry_run:
            self._create_directories(extensions_mapping.keys())
        
        # Processar arquivos
        for file_path in self.source_dir.iterdir():
            if file_path.is_file():
                stats["total_files"] += 1
                result = self._process_file(file_path, extensions_mapping, dry_run)
                
                if result == "moved":
                    stats["moved_files"] += 1
                elif result == "skipped":
                    stats["skipped_files"] += 1
                else:
                    stats["errors"] += 1
        
        self._log_stats(stats)
        return stats
    
    def _create_directories(self, category_names: List[str]):
        """Cria os diretórios de destino."""
        for category in category_names:
            dest_dir = self.source_dir / category
            if not dest_dir.exists():
                dest_dir.mkdir(exist_ok=True)
                logging.info(f"Diretório criado: {dest_dir}")
    
    def _process_file(self, file_path: Path, extensions_mapping: Dict, dry_run: bool) -> str:
        """
        Processa um arquivo individual.
        
        Returns:
            "moved", "skipped", ou "error"
        """
        try:
            file_extension = file_path.suffix.lower()
            category = self._get_category(file_extension, extensions_mapping)
            
            if not category:
                logging.debug(f"Extensão não mapeada: {file_extension} - {file_path.name}")
                return "skipped"
            
            dest_dir = self.source_dir / category
            dest_path = dest_dir / file_path.name
            
            # Verificar se arquivo já existe no destino
            if dest_path.exists():
                if self.config.get("move_duplicates", True):
                    dest_path = self._get_unique_filename(dest_path)
                else:
                    logging.info(f"Arquivo já existe, pulando: {file_path.name}")
                    return "skipped"
            
            if dry_run:
                logging.info(f"[DRY RUN] Moveria: {file_path.name} -> {category}/")
                return "moved"
            
            # Fazer backup se configurado
            if self.config.get("backup_before_move", False):
                self._backup_file(file_path)
            
            # Mover arquivo
            shutil.move(str(file_path), str(dest_path))
            logging.info(f"Arquivo movido: {file_path.name} -> {category}/")
            
            # Atualizar estatísticas
            if "categories" not in self.config:
                self.config["categories"] = {}
            if category not in self.config["categories"]:
                self.config["categories"][category] = 0
            self.config["categories"][category] += 1
            
            return "moved"
            
        except Exception as e:
            logging.error(f"Erro ao processar {file_path.name}: {e}")
            return "error"
    
    def _get_category(self, extension: str, extensions_mapping: Dict) -> Optional[str]:
        """Determina a categoria baseada na extensão do arquivo."""
        for category, extensions in extensions_mapping.items():
            if extension in extensions:
                return category
        return None
    
    def _get_unique_filename(self, file_path: Path) -> Path:
        """Gera um nome único para o arquivo se já existir."""
        counter = 1
        original_name = file_path.stem
        extension = file_path.suffix
        
        while file_path.exists():
            new_name = f"{original_name}_{counter}{extension}"
            file_path = file_path.parent / new_name
            counter += 1
        
        return file_path
    
    def _backup_file(self, file_path: Path):
        """Faz backup do arquivo antes de movê-lo."""
        backup_dir = self.source_dir / "backup"
        backup_dir.mkdir(exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        backup_name = f"{file_path.stem}_{timestamp}{file_path.suffix}"
        backup_path = backup_dir / backup_name
        
        shutil.copy2(file_path, backup_path)
        logging.info(f"Backup criado: {backup_path}")
    
    def _log_stats(self, stats: Dict):
        """Registra estatísticas das operações."""
        logging.info("=== ESTATÍSTICAS DA ORGANIZAÇÃO ===")
        logging.info(f"Total de arquivos processados: {stats['total_files']}")
        logging.info(f"Arquivos movidos: {stats['moved_files']}")
        logging.info(f"Arquivos pulados: {stats['skipped_files']}")
        logging.info(f"Erros: {stats['errors']}")
        
        if stats.get("categories"):
            logging.info("Arquivos por categoria:")
            for category, count in stats["categories"].items():
                logging.info(f"  {category}: {count} arquivos")
    
    def monitor_directory(self, interval: int = 60):
        """
        Monitora o diretório continuamente.
        
        Args:
            interval: Intervalo em segundos entre verificações
        """
        logging.info(f"Iniciando monitoramento do diretório: {self.source_dir}")
        logging.info(f"Intervalo de verificação: {interval} segundos")
        logging.info("Pressione Ctrl+C para parar")
        
        try:
            while True:
                self.organize_files()
                time.sleep(interval)
        except KeyboardInterrupt:
            logging.info("Monitoramento interrompido pelo usuário")


def main():
    """Função principal do script."""
    parser = argparse.ArgumentParser(
        description="Script de Organização de Arquivos",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos de uso:
  python file_organizer.py Downloads
  python file_organizer.py Downloads --dry-run
  python file_organizer.py Downloads --monitor --interval 30
  python file_organizer.py Downloads --config my_config.json
        """
    )
    
    parser.add_argument(
        "source_directory",
        help="Diretório fonte para organizar"
    )
    
    parser.add_argument(
        "--config", "-c",
        default="config.json",
        help="Arquivo de configuração JSON (padrão: config.json)"
    )
    
    parser.add_argument(
        "--dry-run", "-d",
        action="store_true",
        help="Simula as operações sem mover arquivos"
    )
    
    parser.add_argument(
        "--monitor", "-m",
        action="store_true",
        help="Monitora o diretório continuamente"
    )
    
    parser.add_argument(
        "--interval", "-i",
        type=int,
        default=60,
        help="Intervalo em segundos para monitoramento (padrão: 60)"
    )
    
    args = parser.parse_args()
    
    # Verificar se diretório existe
    if not os.path.exists(args.source_directory):
        print(f"Erro: Diretório '{args.source_directory}' não existe!")
        return 1
    
    # Criar organizador
    organizer = FileOrganizer(args.source_directory, args.config)
    
    if args.monitor:
        organizer.monitor_directory(args.interval)
    else:
        stats = organizer.organize_files(args.dry_run)
        
        if args.dry_run:
            print("\n=== SIMULAÇÃO CONCLUÍDA ===")
        else:
            print("\n=== ORGANIZAÇÃO CONCLUÍDA ===")
        
        print(f"Total de arquivos: {stats.get('total_files', 0)}")
        print(f"Movidos: {stats.get('moved_files', 0)}")
        print(f"Pulados: {stats.get('skipped_files', 0)}")
        print(f"Erros: {stats.get('errors', 0)}")
    
    return 0


if __name__ == "__main__":
    exit(main())
