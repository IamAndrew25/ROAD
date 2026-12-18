class Trabajo:
    def __init__(self, titulo, tipo, ano, descripcion):
        self.titulo = titulo
        self.tipo = tipo
        self.ano = ano
        self.descripcion = descripcion

    def __str__(self):
        return f"{self.titulo} - {self.tipo} ({self.ano}): {self.descripcion}"     

    def to_dict(self):
        return {"titulo": self.titulo, "tipo": self.tipo, "ano": self.ano, "descripcion": self.descripcion} 
        
