import typing
import strawberry
from strawberry.fastapi import GraphQLRouter
@strawberry.type
class Product:
    id: int
    title: str
    price: float
    in_stock: bool
    description: str

# Имитация базы данных
MOCK_PRODUCTS = [
    Product(id=1, title="Ноутбук", price=1200.0, in_stock=True, description="Мощный рабочий ноутбук"),
    Product(id=2, title="Мышь", price=25.5, in_stock=False, description="Беспроводная офисная мышь"),
]
@strawberry.type
class Query:
    @strawberry.field
    def products(self) -> typing.List[Product]:
        return MOCK_PRODUCTS

schema = strawberry.Schema(query=Query)
graphql_app = GraphQLRouter(schema)


