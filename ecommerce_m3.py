# Catalogo de productos (lista de diccionarios)
# Uso los productos del portafolio de productos del módulo 2.
catalogo = [
    {
        "id": 1,
        "nombre": "Raqueta Wilson Pro Staff",
        "categoria": "raquetas",
        "precio": 89990,
    },
    {
        "id": 2,
        "nombre": "Zapatillas Asics Gel-Dedicate",
        "categoria": "calzado",
        "precio": 49990,
    },
    {"id": 3, "nombre": "Pelotas Babolat x4", "categoria": "pelotas", "precio": 8990},
    {
        "id": 4,
        "nombre": "Overgrip Wilson Pro x3",
        "categoria": "accesorios",
        "precio": 4990,
    },
    {
        "id": 5,
        "nombre": "Camiseta Torino Verde Ellesse",
        "categoria": "ropa",
        "precio": 19990,
    },
    {
        "id": 6,
        "nombre": "Antivibrador Head Xtra Damp x2",
        "categoria": "accesorios",
        "precio": 8990,
    },
]

# Carrito de compras (lista vacia que se llenará con los productos seleccionados)
carrito = []

# antes de definir la funcion mostrar_menu, quiero dejar plasmados los colores
# que aparecen en el menu del pdf de la actividad,
# para esto utilice la inteligencia artificial de chatgpt, y me dio los siguientes codigos.
# --- COLORES ---
VERDE_OSCURO = "\033[32m"
VERDE_AMARILLO = "\033[33m"
MORADO = "\033[35m"
AZUL = "\033[34m"
NARANJO = "\033[38;5;208m"
ROJO = "\033[31m"
NEGRITA = "\033[1m"
RESET = "\033[0m"

# Función para mostrar el menú principal


def mostrar_menu():
    """Muestra el menú principal del ecommerce."""
    print("\n" + "="*45)
    print(NEGRITA + "   🎾 Bienvenido/a a El Rincón del Tenis" + RESET)
    print("=" * 45)
    print(VERDE_OSCURO + "1) Ver catálogo de productos" + RESET)
    print(VERDE_AMARILLO + "2) Buscar producto por nombre o categoría" + RESET)
    print(MORADO + "3) Agregar producto al carrito" + RESET)
    print(AZUL + "4) Ver carrito y total" + RESET)
    print(NARANJO + "5) Vaciar carrito" + RESET)
    print(ROJO + "0) Salir" + RESET)
    print("=" * 45)


# Función para mostrar el catálogo de productos


def listar_productos(catalogo):
    """Muestra todos los productos del catálogo y retorna la cantidad de productos."""

    print("\n" + VERDE_OSCURO + NEGRITA + "CATÁLOGO DE PRODUCTOS" + RESET)
    print(
        f"{'ID':<5} {'NOMBRE':<35} {'CATEGORÍA':<12} {'PRECIO':>10}"
    )  # utilizo formato para que se vea mas bonito
    print("-" * 65)
    for producto in catalogo:
        print(
            f"{producto['id']:<5} "
            f"{producto['nombre']:<35} "
            f"{producto['categoria']:<12} "
            f"${producto['precio']:>9,.0f}"
        )
    print("-" * 65)
    print(f"Total de productos: {len(catalogo)}")
    return len(catalogo)  # retorna cantidad de productos


# Función para buscar productos


def buscar_productos(catalogo):
    """Busca productos por nombre o categoría y retorna los resultados."""

    # muestra las categorías disponibles
    categorias = []
    for producto in catalogo:
        if producto["categoria"] not in categorias:
            categorias.append(producto["categoria"])

    print("\n" + AZUL + "Categorías disponibles: " + ", ".join(categorias) + RESET)
    print(AZUL + "También puedes buscar por nombre del producto." + RESET)

    resultados = []
    seguir_buscando = True

    while seguir_buscando:
        texto = input("\nIngresa el nombre o categoría a buscar: ").lower()

        # valida que no esté vacío
        if texto == "":
            print(ROJO + "Debes ingresar algo para buscar." + RESET)
            continue

        resultados = []

        # recorre el catálogo buscando coincidencias
        for producto in catalogo:
            nombre_coincide = texto in producto["nombre"].lower()
            categoria_coincide = texto in producto["categoria"].lower()

            if nombre_coincide or categoria_coincide:
                resultados.append(producto)
            else:
                continue

        # muestra los resultados
        if len(resultados) > 0:
            print(
                "\n"
                + VERDE_OSCURO
                + NEGRITA
                + f"--- {len(resultados)} PRODUCTO(S) ENCONTRADO(S) ---"
                + RESET
            )
            print(f"{'ID':<5} {'NOMBRE':<35} {'CATEGORÍA':<12} {'PRECIO':>10}")
            print("-" * 65)
            for producto in resultados:
                print(
                    f"{producto['id']:<5} "
                    f"{producto['nombre']:<35} "
                    f"{producto['categoria']:<12} "
                    f"${producto['precio']:>9,.0f}"
                )
            print("-" * 65)
            seguir_buscando = False
        else:
            print(ROJO + f"\nNo se encontraron productos con '{texto}'." + RESET)
            intentar = input(
                ROJO + "¿Deseas intentar de nuevo? (s/n): " + RESET
            ).lower()
            if intentar == "s":
                seguir_buscando = True
            else:
                seguir_buscando = False

    return resultados


# Funcion agregar al carrito


def agregar_al_carrito(catalogo, carrito):
    """Agrega un producto al carrito y retorna True si se agregó, False si hubo error."""

    # muestra el catálogo para que el usuario vea los ids
    listar_productos(catalogo)

    agregado = False
    seguir_intentando = True

    while seguir_intentando:
        # pide y valida el id del producto
        id_texto = input("\nIngresa el ID del producto: ")

        if not id_texto.isdigit():
            print(ROJO + "El ID debe ser un número entero." + RESET)
            continue

        id_ingresado = int(id_texto)

        # busca el producto en el catálogo
        producto_encontrado = None
        for producto in catalogo:
            if producto["id"] == id_ingresado:
                producto_encontrado = producto
                break

        # valida que el id exista
        if producto_encontrado == None:
            print(ROJO + f"\nNo existe un producto con ID {id_ingresado}." + RESET)
            intentar = input(
                ROJO + "¿Deseas intentar con otro ID? (s/n): " + RESET
            ).lower()
            if intentar == "s":
                seguir_intentando = True
            else:
                seguir_intentando = False

        else:
            # pide y valida la cantidad
            cantidad_valida = False
            while not cantidad_valida:
                cantidad_texto = input(
                    f"¿Cuántas unidades de '{producto_encontrado['nombre']}' deseas agregar? "
                )

                if not cantidad_texto.isdigit():
                    print(ROJO + "La cantidad debe ser un número entero." + RESET)
                elif int(cantidad_texto) <= 0:
                    print(
                        ROJO
                        + "La cantidad debe ser mayor a 0. Intenta de nuevo."
                        + RESET
                    )
                else:
                    cantidad_valida = True

            cantidad = int(cantidad_texto)

            # calcula el subtotal
            subtotal = producto_encontrado["precio"] * cantidad

            # verifica si el producto ya está en el carrito
            producto_en_carrito = None
            for item in carrito:
                if item["id"] == producto_encontrado["id"]:
                    producto_en_carrito = item
                    break

            if producto_en_carrito != None:
                # si ya existe, suma la cantidad y recalcula el subtotal
                producto_en_carrito["cantidad"] += cantidad
                producto_en_carrito["subtotal"] = (
                    producto_en_carrito["cantidad"] * producto_en_carrito["precio"]
                )
                print(
                    VERDE_OSCURO
                    + f"\n✅ '{producto_encontrado['nombre']}' actualizado en el carrito."
                    + RESET
                )
                print(
                    VERDE_OSCURO
                    + f"   Cantidad total: {producto_en_carrito['cantidad']}"
                    + RESET
                )
                print(
                    VERDE_OSCURO
                    + f"   Subtotal: ${producto_en_carrito['subtotal']:,.0f}"
                    + RESET
                )
            else:
                # si no existe, lo agrega normalmente
                carrito.append(
                    {
                        "id": producto_encontrado["id"],
                        "nombre": producto_encontrado["nombre"],
                        "precio": producto_encontrado["precio"],
                        "cantidad": cantidad,
                        "subtotal": subtotal,
                    }
                )
                print(
                    VERDE_OSCURO
                    + f"\n✅ '{producto_encontrado['nombre']}' x{cantidad} agregado al carrito."
                    + RESET
                )
                print(VERDE_OSCURO + f"   Subtotal: ${subtotal:,.0f}" + RESET)

            agregado = True
            seguir_intentando = False

    return agregado


# Funcion mostrar carrito y total


def mostrar_carrito_y_total(carrito):
    """Muestra los productos del carrito y retorna el total a pagar."""
    print("\n" + AZUL + NEGRITA + "🛒 TU CARRITO" + RESET)
    print("-" * 65)

    # valida si el carrito está vacío
    if len(carrito) == 0:
        print(ROJO + "Tu carrito está vacío." + RESET)
        print("-" * 65)
        return 0

    # muestra los productos del carrito
    print(f"{'ID':<5} {'NOMBRE':<25} {'CANT':>5} {'P.UNIT':>10} {'SUBTOTAL':>10}")
    print("-" * 65)

    total = 0
    for item in carrito:
        print(
            f"{item['id']:<5} "
            f"{item['nombre']:<25} "
            f"{item['cantidad']:>5} "
            f"${item['precio']:>9,.0f} "
            f"${item['subtotal']:>9,.0f}"
        )
        total += item["subtotal"]

    print("-" * 65)
    print(VERDE_AMARILLO + NEGRITA + f"{'TOTAL A PAGAR:':>47} ${total:>9,.0f}" + RESET)
    print("-" * 65)

    return total


# Funcion vaciar carrito


def vaciar_carrito(carrito):
    """Vacía el carrito y retorna el carrito vacío."""

    # valida si el carrito ya está vacío
    if len(carrito) == 0:
        print(ROJO + "\nTu carrito ya está vacío." + RESET)
        return carrito

    # muestra el carrito antes de vaciar
    print(NARANJO + "\nEstos son los productos que perderás:" + RESET)
    mostrar_carrito_y_total(carrito)

    # pide confirmación antes de vaciar
    confirmacion = input(
        NARANJO + "¿Estás seguro que deseas vaciar el carrito? (s/n): " + RESET
    ).lower()

    if confirmacion == "s":
        carrito.clear()
        print(VERDE_OSCURO + "\n✅ Carrito vaciado exitosamente." + RESET)
    elif confirmacion == "n":
        print(AZUL + "\nTu carrito NO se ha vaciado, sigue intacto." + RESET)
    else:
        print(ROJO + "\nNO es una opción valida, se cancela la operación." + RESET)

    return carrito


# Menu principal

print(NEGRITA + "\n🎾 Iniciando El Rincón del Tenis..." + RESET)

opcion = ""
while opcion != "0":
    mostrar_menu()
    opcion = input(
        "\nElige una opción: "
    ).strip()  # .strip() es para eliminar los espacion asi no hay errores de espacios accidentales

    if opcion == "1":
        listar_productos(catalogo)
    elif opcion == "2":
        buscar_productos(catalogo)
    elif opcion == "3":
        agregar_al_carrito(catalogo, carrito)
    elif opcion == "4":
        mostrar_carrito_y_total(carrito)
    elif opcion == "5":
        vaciar_carrito(carrito)
    elif opcion == "0":
        print(
            ROJO
            + "\n👋 ¡Hasta pronto! Gracias por visitar El Rincón del Tenis."
            + RESET
        )
    else:
        print(
            ROJO + "\n❌ Opción inválida. Por favor elige una opción del menú." + RESET
        )
