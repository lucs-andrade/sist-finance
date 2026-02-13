"""Serviço de gerenciamento de categorias."""
from typing import List, Optional
from sqlalchemy.orm import Session
from models.categoria import Categoria
from repositories.base_repository import BaseRepository


class CategoriaRepository(BaseRepository[Categoria]):
    """Repository para operações com categorias."""
    
    def __init__(self, db: Session):
        super().__init__(Categoria, db)
    
    def get_by_nome(self, nome: str) -> Optional[Categoria]:
        """Busca categoria por nome."""
        return self.db.query(self.model).filter(self.model.nome.ilike(nome)).first()


class CategoriaService:
    """Serviço para gerenciamento de categorias."""
    
    # Categorias padrão
    CATEGORIAS_PADRAO = [
        {"nome": "alimentacao", "descricao": "Alimentação"},
        {"nome": "transporte", "descricao": "Transporte"},
        {"nome": "moradia", "descricao": "Moradia/Aluguel"},
        {"nome": "lazer", "descricao": "Lazer e Entretenimento"},
        {"nome": "saude", "descricao": "Saúde"},
        {"nome": "educacao", "descricao": "Educação"},
        {"nome": "vestuario", "descricao": "Vestuário"},
        {"nome": "tecnologia", "descricao": "Tecnologia"},
        {"nome": "contas", "descricao": "Contas e Serviços"},
        {"nome": "outros", "descricao": "Outros"},
    ]
    
    def __init__(self, db: Session):
        self.db = db
        self.repository = CategoriaRepository(db)
        self._inicializar_categorias()
    
    def _inicializar_categorias(self) -> None:
        """Inicializa categorias padrão se não existirem."""
        for cat_data in self.CATEGORIAS_PADRAO:
            categoria = self.repository.get_by_nome(cat_data["nome"])
            if not categoria:
                categoria = Categoria(
                    nome=cat_data["nome"],
                    descricao=cat_data["descricao"]
                )
                self.repository.create(categoria)
    
    def criar_categoria(self, nome: str, descricao: Optional[str] = None) -> Categoria:
        """Cria uma nova categoria."""
        # Verifica se já existe
        existente = self.repository.get_by_nome(nome)
        if existente:
            raise ValueError(f"Categoria '{nome}' já existe")
        
        categoria = Categoria(nome=nome, descricao=descricao)
        return self.repository.create(categoria)
    
    def listar_categorias(self) -> List[Categoria]:
        """Lista todas as categorias."""
        return self.repository.get_all()
    
    def get_categoria(self, categoria_id: int) -> Optional[Categoria]:
        """Busca categoria por ID."""
        return self.repository.get(categoria_id)
    
    def get_categoria_por_nome(self, nome: str) -> Optional[Categoria]:
        """Busca categoria por nome."""
        return self.repository.get_by_nome(nome)

