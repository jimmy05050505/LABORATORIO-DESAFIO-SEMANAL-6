class Libro:
    """
    Clase que representa un libro con métodos especiales
    para operaciones comunes como comparación y representación.
    """
    
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas
    
    def __str__(self):
        return f"'{self.titulo}' por {self.autor}"
    

    def __repr__(self):
        return f"Libro('{self.titulo}', '{self.autor}', {self.paginas})"
    
    
    def __eq__(self, otro):
        if isinstance(otro, Libro):
            return (self.titulo == otro.titulo and 
                   self.autor == otro.autor)
        return False
    
    
    def __len__(self):
        return self.paginas
    
    
    def __add__(self, otro):
        if isinstance(otro, Libro):
            return self.paginas + otro.paginas
        return self.paginas + otro


if __name__ == "__main__":
    libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 417)
    libro2 = Libro("El principito", "Antoine de Saint-Exupéry", 96)
    libro3 = Libro("Cien años de soledad", "Gabriel García Márquez", 417)
    
    print("=== PRUEBA DE MÉTODOS ESPECIALES ===")
    print(f"String: {libro1}")
    print(f"Repr: {repr(libro1)}")
    print(f"¿libro1 == libro3? {libro1 == libro3}")
    print(f"¿libro1 == libro2? {libro1 == libro2}")
    print(f"Páginas de libro1: {len(libro1)}")
    print(f"Suma de páginas: {libro1 + libro2}")