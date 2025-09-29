def calcular_resultados(rounds):
    resultados_totales = {}

    for ronda_idx, ronda in enumerate(rounds, start=1):
        # Calculamos los puntos de cada equipo en la ronda usando map
        clasificacion_ronda = dict(map(
            lambda equipo: (
                equipo[0],
                equipo[1]['innovacion'] * 3 + equipo[1]['presentacion'] * 1 - (1 if equipo[1]['errores'] else 0)
            ),
            ronda.items()
        ))

        # Actualizamos estadísticas totales del equipo
        for equipo, stats in ronda.items():
            if equipo not in resultados_totales:
                resultados_totales[equipo] = {'innovacion': 0, 'presentacion': 0, 'errores': 0, 'mejor': 0, 'puntos': 0}
            resultados_totales[equipo]['innovacion'] += stats['innovacion']
            resultados_totales[equipo]['presentacion'] += stats['presentacion']
            resultados_totales[equipo]['errores'] += 1 if stats['errores'] else 0
            resultados_totales[equipo]['puntos'] += clasificacion_ronda[equipo]

        # Determinamos el mejor de la ronda
        mvp = max(clasificacion_ronda, key=clasificacion_ronda.get)
        resultados_totales[mvp]['mejor'] += 1

        # Mostramos el ranking de la ronda con puntajes de la ronda y el mejor de cada una
        print(f"Ronda {ronda_idx}:")
        print("Equipo    Innovacion   Presentacion   Errores   Puntos")
        print("______________________________________________________")
        list(map(
            lambda x: print(f"{x[0]:<10}{ronda[x[0]]['innovacion']:<13}{ronda[x[0]]['presentacion']:<15}{ronda[x[0]]['errores']:<9}{x[1]:<6}"),
            sorted(clasificacion_ronda.items(), key=lambda x: x[1], reverse=True)
        ))
        print("______________________________________________________")
        print(f"Mejor ronda {ronda_idx}: {mvp}\n")

    return resultados_totales


# Mostramos el Tabla final
def mostrar_resultados_final(resultados_totales):
    print("Tabla final:")
    print("Equipo    Innovacion   Presentacion   Errores   Mejor   Puntos")
    print("______________________________________________________________")
    list(map(
        lambda x: print(f"{x[0]:<10}{x[1]['innovacion']:<13}{x[1]['presentacion']:<15}{x[1]['errores']:<9}{x[1]['mejor']:<7}{x[1]['puntos']:<6}"),
        sorted(resultados_totales.items(), key=lambda x: x[1]['puntos'], reverse=True)
    ))
    print("______________________________________________________________")


