from typing import Annotated
from pydantic import BaseModel, Field
from workout_api.contrib.schemas import BaseSchema

class Atleta(BaseSchema):
    nome: Annotated[str, Field(description='Nome do atleta', example='Joao', max_length = 50)]
    cpf: Annotated[str, Field(description='Cpf do atleta', example='12345678900', max_length = 11)]
    idade: Annotated[int, Field(description='Idade do atleta', example=20)]
    peso: Annotated[PositiveFloat, Field(description='Peso do atleta', example=83.7)]
    altura: Annotated[PostiveFloat, Field(description='Altura do atleta', example=1.80)]
    sexo: Annotated[str, Field(description='Sexo do atleta', example='M', max_length = 1)]
    