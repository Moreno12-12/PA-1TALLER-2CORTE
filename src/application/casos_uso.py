from src.domain.puertos import RepositorioImagenProducto, RepositorioProducto


def listar_productos(repositorio: RepositorioProducto):
  return repositorio.leer_productos()


def listar_imagenes(repositorio: RepositorioImagenProducto):
  return repositorio.leer_imagenes()


def crear_producto(
  repositorio: RepositorioProducto, producto: str, marca: str, precio: float
):
  return repositorio.crear_producto(producto, marca, precio)


def actualizar_producto(
  repositorio: RepositorioProducto,
  idproducto: int,
  producto: str,
  marca: str,
  precio: float
):
  return repositorio.actualizar_producto(idproducto, producto, marca, precio)


def eliminar_producto(repositorio: RepositorioProducto, idproducto: int):
  return repositorio.eliminar_producto(idproducto)


def existe_producto(
  repositorio: RepositorioProducto, producto: str, exclude_id: int | None = None
):
  return repositorio.existe_producto(producto, exclude_id)


def crear_imagen(
  repositorio: RepositorioImagenProducto, producto: str, descripcion: str, url: str
):
  return repositorio.crear_imagen(producto, descripcion, url)


def actualizar_imagen(
  repositorio: RepositorioImagenProducto,
  id_imagen: str,
  producto: str,
  descripcion: str,
  url: str
):
  return repositorio.actualizar_imagen(id_imagen, producto, descripcion, url)


def eliminar_imagen(repositorio: RepositorioImagenProducto, id_imagen: str):
  return repositorio.eliminar_imagen(id_imagen)
