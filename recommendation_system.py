"""Sistema de recomendacion de productos con KNN."""

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score


SEMILLA = 42
CARACTERISTICAS = [
    "presupuesto",
    "interes_tecnologia",
    "interes_deportes",
]


def generar_datos_sinteticos(cantidad: int = 300) -> pd.DataFrame:
    """Genera preferencias reproducibles y su categoria recomendada."""
    if cantidad < 100:
        raise ValueError("Se requieren al menos 100 registros.")

    generador = np.random.default_rng(SEMILLA)
    presupuesto = generador.integers(50_000, 1_500_001, size=cantidad)
    interes_tecnologia = generador.integers(0, 11, size=cantidad)
    interes_deportes = generador.integers(0, 11, size=cantidad)

    # La categoria sintetica depende de las preferencias y del presupuesto.
    presupuesto_normalizado = (presupuesto - 50_000) / (1_500_000 - 50_000) * 10
    puntaje_tecnologia = interes_tecnologia * 1.2 + presupuesto_normalizado * 0.25
    puntaje_deportes = interes_deportes * 1.2 + presupuesto_normalizado * 0.15
    puntaje_accesorios = (
        (10 - interes_tecnologia) * 0.45
        + (10 - interes_deportes) * 0.45
        + (10 - presupuesto_normalizado) * 0.15
    )
    puntajes = np.column_stack(
        [puntaje_tecnologia, puntaje_deportes, puntaje_accesorios]
    )
    categorias = np.array(["Tecnologia", "Deportes", "Accesorios"])[
        np.argmax(puntajes, axis=1)
    ]

    return pd.DataFrame(
        {
            "presupuesto": presupuesto,
            "interes_tecnologia": interes_tecnologia,
            "interes_deportes": interes_deportes,
            "categoria": categorias,
        }
    )


# El conjunto de datos se crea con una semilla fija para que sea reproducible.
datos = generar_datos_sinteticos()
X = datos[CARACTERISTICAS]
y = datos["categoria"]

# Se reserva el 20% de los registros para evaluar el modelo.
X_entrenamiento, X_prueba, y_entrenamiento, y_prueba = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=SEMILLA,
    stratify=y,
)

# Se ajusta el escalador solo con los datos de entrenamiento para evitar fuga
# de informacion desde el conjunto de prueba.
escalador = StandardScaler()
X_entrenamiento_escalado = escalador.fit_transform(X_entrenamiento)
X_prueba_escalado = escalador.transform(X_prueba)

modelo = KNeighborsClassifier(n_neighbors=5)
modelo.fit(X_entrenamiento_escalado, y_entrenamiento)
exactitud = accuracy_score(y_prueba, modelo.predict(X_prueba_escalado))


def recomendar_categoria(
    presupuesto: float,
    interes_tecnologia: int,
    interes_deportes: int,
) -> str:
    """Recomienda una categoria usando el presupuesto e intereses del usuario.

    Los intereses deben estar entre 0 y 10 y el presupuesto debe ser positivo,
    expresado en pesos chilenos.
    """
    valores = np.array([presupuesto, interes_tecnologia, interes_deportes])
    if not np.isfinite(valores).all():
        raise ValueError("Las preferencias deben ser valores numericos finitos.")
    if presupuesto <= 0:
        raise ValueError("El presupuesto debe ser mayor que cero.")
    if not 0 <= interes_tecnologia <= 10 or not 0 <= interes_deportes <= 10:
        raise ValueError("Los intereses deben estar entre 0 y 10.")

    preferencias = pd.DataFrame(
        [[presupuesto, interes_tecnologia, interes_deportes]],
        columns=CARACTERISTICAS,
    )
    preferencias_escaladas = escalador.transform(preferencias)
    return str(modelo.predict(preferencias_escaladas)[0])


if __name__ == "__main__":
    print(f"Registros sinteticos: {len(datos)}")
    print(f"Exactitud del modelo: {exactitud:.2%}")
    print("\nEjemplos de recomendacion:")
    print(
        "Presupuesto $900.000, tecnologia 9/10, deportes 2/10 -> "
        f"{recomendar_categoria(900_000, 9, 2)}"
    )
    print(
        "Presupuesto $350.000, tecnologia 2/10, deportes 9/10 -> "
        f"{recomendar_categoria(350_000, 2, 9)}"
    )