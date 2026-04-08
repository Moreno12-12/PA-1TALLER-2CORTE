from src.config.mongo_connection import get_mongo_connection
from src.config.mysql_connection import get_mysql_connection
from bson.objectid import ObjectId


class ProductoMysql:

  @staticmethod
  def leer_productos():
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("SELECT * FROM producto AS p")
      datos = cursor.fetchall()
      connection.close()

    return datos

  @staticmethod
  def existe_producto(producto, exclude_id=None):
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      if exclude_id is None:
        cursor.execute(
          """
          SELECT idproducto FROM producto
          WHERE LOWER(TRIM(producto)) = LOWER(TRIM(%s))
          LIMIT 1
          """,
          (producto,),
        )
      else:
        cursor.execute(
          """
          SELECT idproducto FROM producto
          WHERE LOWER(TRIM(producto)) = LOWER(TRIM(%s))
            AND idproducto <> %s
          LIMIT 1
          """,
          (producto, exclude_id),
        )
      existe = cursor.fetchone() is not None
      connection.close()
    return existe

  @staticmethod
  def crear_producto(producto, marca, precio):
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute(
        "INSERT INTO producto (producto, marca, precio) VALUES (%s, %s, %s)",
        (producto, marca, precio),
      )
      connection.commit()
      connection.close()

  @staticmethod
  def actualizar_producto(idproducto, producto, marca, precio):
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute(
        """
        UPDATE producto
        SET producto = %s, marca = %s, precio = %s
        WHERE idproducto = %s
        """,
        (producto, marca, precio, idproducto),
      )
      connection.commit()
      connection.close()

  @staticmethod
  def eliminar_producto(idproducto):
    connection = get_mysql_connection()
    with connection.cursor() as cursor:
      cursor.execute("DELETE FROM producto WHERE idproducto = %s", (idproducto,))
      connection.commit()
      connection.close()


class ImagenProductoMongo:

  @staticmethod
  def leer_imagenes():
    db = get_mongo_connection()
    imagenes = list(db.producto.aggregate([
      {
        "$project": {
          "_id": {
            "$toString": "$_id"
          },
          "producto": 1,
          "descripcion": 1,
          "url": 1
        }
      }
    ]))

    return imagenes

  @staticmethod
  def crear_imagen(producto, descripcion, url):
    db = get_mongo_connection()
    db.producto.insert_one(
      {"producto": producto, "descripcion": descripcion, "url": url}
    )

  @staticmethod
  def actualizar_imagen(id_imagen, producto, descripcion, url):
    db = get_mongo_connection()
    db.producto.update_one(
      {"_id": ObjectId(id_imagen)},
      {"$set": {"producto": producto, "descripcion": descripcion, "url": url}},
    )

  @staticmethod
  def eliminar_imagen(id_imagen):
    db = get_mongo_connection()
    db.producto.delete_one({"_id": ObjectId(id_imagen)})
