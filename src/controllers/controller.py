from flask import Blueprint, redirect, render_template, request, url_for

from src.application.casos_uso import (
  actualizar_imagen,
  actualizar_producto,
  crear_imagen,
  crear_producto,
  eliminar_imagen,
  eliminar_producto,
  existe_producto,
  listar_imagenes,
  listar_productos,
)
from src.domain.puertos import RepositorioImagenProducto, RepositorioProducto


def crear_blueprint_productos(
  repositorio_producto: RepositorioProducto,
  repositorio_imagen: RepositorioImagenProducto,
):
  productos_c = Blueprint(
    'productos_c', __name__, template_folder='../templates'
  )

  @productos_c.route("/productos")
  def obtener_productos():
    mensaje = request.args.get("mensaje", "")
    error = request.args.get("error", "")
    data = listar_productos(repositorio_producto)
    return render_template("productos.html", data=data, mensaje=mensaje, error=error)

  @productos_c.route("/productos/crear", methods=["POST"])
  def crear_producto_r():
    producto = request.form.get("producto", "").strip()
    marca = request.form.get("marca", "").strip()
    precio = request.form.get("precio", "").strip()

    if not producto or not marca or not precio:
      return redirect(
        url_for("productos_c.obtener_productos", error="Todos los campos son obligatorios")
      )

    if existe_producto(repositorio_producto, producto):
      return redirect(
        url_for("productos_c.obtener_productos", error="Ese producto ya existe")
      )

    try:
      precio_value = float(precio)
    except ValueError:
      return redirect(
        url_for("productos_c.obtener_productos", error="El precio debe ser numérico")
      )

    crear_producto(repositorio_producto, producto, marca, precio_value)
    return redirect(
      url_for("productos_c.obtener_productos", mensaje="Producto creado correctamente")
    )

  @productos_c.route("/productos/actualizar/<int:idproducto>", methods=["POST"])
  def actualizar_producto_r(idproducto):
    producto = request.form.get("producto", "").strip()
    marca = request.form.get("marca", "").strip()
    precio = request.form.get("precio", "").strip()

    if not producto or not marca or not precio:
      return redirect(
        url_for("productos_c.obtener_productos", error="Todos los campos son obligatorios")
      )

    if existe_producto(repositorio_producto, producto, idproducto):
      return redirect(
        url_for("productos_c.obtener_productos", error="Ese producto ya existe")
      )

    try:
      precio_value = float(precio)
    except ValueError:
      return redirect(
        url_for("productos_c.obtener_productos", error="El precio debe ser numérico")
      )

    actualizar_producto(repositorio_producto, idproducto, producto, marca, precio_value)
    return redirect(
      url_for("productos_c.obtener_productos", mensaje="Producto actualizado correctamente")
    )

  @productos_c.route("/productos/actualizar", methods=["POST"])
  def actualizar_producto_form_r():
    idproducto = request.form.get("idproducto", "").strip()
    if not idproducto.isdigit():
      return redirect(
        url_for("productos_c.obtener_productos", error="ID de producto inválido")
      )
    return actualizar_producto_r(int(idproducto))

  @productos_c.route("/productos/eliminar/<int:idproducto>", methods=["POST"])
  def eliminar_producto_r(idproducto):
    eliminar_producto(repositorio_producto, idproducto)
    return redirect(
      url_for("productos_c.obtener_productos", mensaje="Producto eliminado correctamente")
    )

  @productos_c.route("/imagenes_productos")
  def obtener_imagenes():
    mensaje = request.args.get("mensaje", "")
    error = request.args.get("error", "")
    data2 = listar_imagenes(repositorio_imagen)
    return render_template(
      "imagenes_productos.html", data2=data2, mensaje=mensaje, error=error
    )

  @productos_c.route("/imagenes_productos/crear", methods=["POST"])
  def crear_imagen_r():
    producto = request.form.get("producto", "").strip()
    descripcion = request.form.get("descripcion", "").strip()
    url = request.form.get("url", "").strip()

    if not producto or not descripcion or not url:
      return redirect(
        url_for("productos_c.obtener_imagenes", error="Todos los campos son obligatorios")
      )

    crear_imagen(repositorio_imagen, producto, descripcion, url)
    return redirect(
      url_for("productos_c.obtener_imagenes", mensaje="Imagen creada correctamente")
    )

  @productos_c.route("/imagenes_productos/actualizar/<string:id_imagen>", methods=["POST"])
  def actualizar_imagen_r(id_imagen):
    producto = request.form.get("producto", "").strip()
    descripcion = request.form.get("descripcion", "").strip()
    url = request.form.get("url", "").strip()

    if not producto or not descripcion or not url:
      return redirect(
        url_for("productos_c.obtener_imagenes", error="Todos los campos son obligatorios")
      )

    actualizar_imagen(repositorio_imagen, id_imagen, producto, descripcion, url)
    return redirect(
      url_for("productos_c.obtener_imagenes", mensaje="Imagen actualizada correctamente")
    )

  @productos_c.route("/imagenes_productos/actualizar", methods=["POST"])
  def actualizar_imagen_form_r():
    id_imagen = request.form.get("id_imagen", "").strip()
    if not id_imagen:
      return redirect(
        url_for("productos_c.obtener_imagenes", error="ID de imagen inválido")
      )
    return actualizar_imagen_r(id_imagen)

  @productos_c.route("/imagenes_productos/eliminar/<string:id_imagen>", methods=["POST"])
  def eliminar_imagen_r(id_imagen):
    eliminar_imagen(repositorio_imagen, id_imagen)
    return redirect(
      url_for("productos_c.obtener_imagenes", mensaje="Imagen eliminada correctamente")
    )

  return productos_c






