"""Script para inicializar o banco de dados."""
from config.database import engine
from models import Base
from sqlalchemy.orm import Session
from config.database import SessionLocal
from services.categoria_service import CategoriaService
from services.saldo_service import SaldoService


def init_database():
    """Inicializa o banco de dados e cria dados iniciais."""
    # Cria tabelas
    Base.metadata.create_all(bind=engine)
    print("✓ Tabelas criadas")
    
    # Inicializa categorias padrão
    db = SessionLocal()
    try:
        categoria_service = CategoriaService(db)
        print("✓ Categorias padrão inicializadas")
        
        # Inicializa saldo
        saldo_service = SaldoService(db)
        saldo_service.get_saldo_atual()  # Cria saldo inicial se não existir
        print("✓ Saldo inicializado")
    finally:
        db.close()
    
    print("\n✅ Banco de dados inicializado com sucesso!")


if __name__ == "__main__":
    init_database()

