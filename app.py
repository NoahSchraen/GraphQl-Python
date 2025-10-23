import typing
import strawberry

@strawberry.type
class Welcome:
    id:strawberry.ID
    nom: str

@strawberry.type
class Query: #creer une requete temporaire "Hello World"

    def resolve_welcome(self, id:strawberry.ID) -> Welcome:
        return Welcome(id=id, nom="Hello World !")
    
schema = strawberry.Schema(query=Query)
