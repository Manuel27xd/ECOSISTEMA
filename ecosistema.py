# region IMPORTACIONES_Y_CONFIGURACION
# Motor web que transforma este script de Python en una aplicación interactiva
import streamlit as st

# Librerías estándar de Python (vienen integradas, no requieren pip install)
import math      # Trigonometría, raíces y constantes escalares
import sqlite3   # Base de datos SQL local en un solo archivo .db
import io        # Manejo de archivos en memoria RAM (bytes/texto) para descargas

# Librerías Core (Sílabo PO-IC-02 y Proyecto)
import numpy as np                         # Vectores, matrices y álgebra lineal
import pandas as pd                        # Tablas de datos (DataFrames)
import matplotlib.pyplot as plt            # Gráficos técnicos 2D normativos
import plotly.graph_objects as go          # Modelos y gráficos 3D interactivos
from scipy.spatial import ConvexHull       # Algoritmos geométricos y topográficos
import sympy as sp                         # Álgebra simbólica (derivadas y ecuaciones)
import openpyxl                            # Lectura y escritura nativa de Excel (.xlsx)
from fpdf import FPDF                      # Generación automática de PDF (paquete fpdf2)

# Librerías Radar de Futuro (Especialidad en Ingeniería Civil)
import ezdxf                               # Generación de planos CAD (.dxf)
from shapely.geometry import Polygon       # Geometría computacional de predios
from anastruct import SystemElements       # Análisis estructural 2D por elementos finitos
from sklearn.linear_model import LinearRegression  # Machine Learning predictivo

# Color institucional de referencia (editable según manual de identidad)
COLOR_UCACUE = "#003366"
ACENTO_UCACUE = "#C59B27"

# Configuración inicial de la pestaña del navegador y uso del ancho completo
st.set_page_config(
    page_title="Universidad Católica de Cuenca — Arsenal Python (15 Librerías Editables)",
    layout="wide"
)

# Estilo institucional aplicado al inicio de la aplicación
st.markdown(
    f"""
    <style>
        .ucacue-banner {{
            background: linear-gradient(90deg, {COLOR_UCACUE} 0%, #0a4c8a 100%);
            color: #FFFFFF;
            padding: 1rem 1.4rem;
            border-radius: 10px;
            border-left: 6px solid {ACENTO_UCACUE};
            margin-bottom: 1rem;
        }}
        .ucacue-banner h1 {{
            margin: 0;
            font-size: 1.55rem;
            color: #FFFFFF;
        }}
        .ucacue-banner p {{
            margin: 0.25rem 0 0 0;
            font-size: 0.95rem;
            opacity: 0.92;
        }}
        [data-testid="stSidebar"] {{
            border-right: 4px solid {COLOR_UCACUE};
        }}
    </style>
    <div class="ucacue-banner">
        <h1>Universidad Católica de Cuenca</h1>
        <p>Facultad de Ingeniería, Industria y Construcción · Arsenal Python (15 Librerías Editables)</p>
    </div>
    """,
    unsafe_allow_html=True
)
# endregion


# region FUNCION_TRANSPARENCIA_DOCENTE
def mostrar_motor(que_hace: str, procedimiento: str, codigo: str, latex: str = None):
    """Abre la 'caja negra' mostrando explicación, fórmula y código real ejecutado."""
    st.divider()
    with st.expander("🔍 ¿Qué está haciendo Python internamente? (Ver proceso y código)", expanded=True):
        st.markdown(f"**Rol de la librería:** {que_hace}")
        if latex:
            st.latex(latex)
        st.info(f"**Proceso paso a paso:** {procedimiento}")
        st.markdown("**Código ejecutado:**")
        st.code(codigo, language="python")
# endregion


# region MENU_LATERAL
st.sidebar.markdown(f"<h2 style='color:{COLOR_UCACUE}; margin-bottom:0;'>Universidad Católica de Cuenca</h2>", unsafe_allow_html=True)
st.sidebar.title("Arsenal del Ingeniero Civil")
st.sidebar.markdown("Seleccione una librería en orden progresivo (todas son 100% editables):")

# Menú progresivo con las 15 librerías exactas, cerrando con Streamlit en el puesto 15
modulo = st.sidebar.selectbox(
    "Módulo activo:",
    [
        "1. math (Estática escalar)",
        "2. numpy (Álgebra lineal)",
        "3. pandas (Topografía en tablas)",
        "4. matplotlib (Diagramas 2D)",
        "5. plotly (Terreno 3D)",
        "6. scipy (Área de lote irregular)",
        "7. sympy (Derivadas y ecuaciones)",
        "8. openpyxl (Planilla Excel)",
        "9. sqlite3 (Base de datos de obra)",
        "10. fpdf2 (Memoria en PDF)",
        "11. ezdxf (Plano CAD automático)",
        "12. shapely (Intersección de predios)",
        "13. anastruct (Análisis estructural 2D)",
        "14. scikit-learn (Predicción de f'c)",
        "15. streamlit (Controles de interfaz)"
    ]
)
# endregion


# region MODULO_1_MATH
if modulo == "1. math (Estática escalar)":
    st.header("1. `math`: Descomposición de Fuerzas en un Tensor")
    st.markdown("Edite la magnitud de la fuerza y el ángulo de inclinación del cable.")

    col1, col2 = st.columns(2)
    F = col1.number_input("Fuerza en el cable F (kN):", min_value=0.1, value=85.0, step=5.0)
    angulo_deg = col2.slider("Ángulo de inclinación θ (°):", min_value=0, max_value=90, value=35)

    # Python exige radianes en funciones trigonométricas
    angulo_rad = math.radians(angulo_deg)
    Fx = F * math.cos(angulo_rad)
    Fy = F * math.sin(angulo_rad)

    m1, m2, m3 = st.columns(3)
    m1.metric("Componente Horizontal (Fx)", f"{Fx:.2f} kN")
    m2.metric("Componente Vertical (Fy)", f"{Fy:.2f} kN")
    m3.metric("Verificación √(Fx² + Fy²)", f"{math.hypot(Fx, Fy):.2f} kN")

    mostrar_motor(
        que_hace="Convierte ángulos a radianes y evalúa funciones trigonométricas y geométricas escalares con precisión exacta.",
        latex=rf"F_x = {F:.2f}\cos({angulo_deg}^\circ) = {Fx:.2f}\text{{ kN}} \quad | \quad F_y = {F:.2f}\sin({angulo_deg}^\circ) = {Fy:.2f}\text{{ kN}}",
        procedimiento=f"1) Convierte {angulo_deg}° a {angulo_rad:.4f} rad. 2) Calcula Fx y Fy multiplicando F={F} kN por coseno y seno. 3) Verifica la resultante con math.hypot().",
        codigo=f"""import math
angulo_rad = math.radians({angulo_deg})
Fx = {F} * math.cos(angulo_rad)
Fy = {F} * math.sin(angulo_rad)
resultante = math.hypot(Fx, Fy)"""
    )
# endregion


# region MODULO_2_NUMPY
elif modulo == "2. numpy (Álgebra lineal)":
    st.header("2. `numpy`: Resolución de Sistemas de Ecuaciones ($A \\cdot x = b$)")
    st.markdown("Edite directamente los coeficientes de la matriz $A$ y el vector de cargas $b$:")

    df_sistema = pd.DataFrame({
        "Coef. R1": [2.0, 1.0, 1.0],
        "Coef. R2": [1.0, -3.0, 1.0],
        "Coef. R3": [-1.0, 2.0, 1.0],
        "Carga b (kN)": [10.0, 5.0, 12.0]
    }, index=["Ecuación 1", "Ecuación 2", "Ecuación 3"])

    df_edit = st.data_editor(df_sistema, use_container_width=True)

    A = df_edit[["Coef. R1", "Coef. R2", "Coef. R3"]].to_numpy(dtype=float)
    b = df_edit["Carga b (kN)"].to_numpy(dtype=float)

    try:
        reacciones = np.linalg.solve(A, b)
        det_A = np.linalg.det(A)

        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Reacción R1", f"{reacciones[0]:.2f} kN")
        c2.metric("Reacción R2", f"{reacciones[1]:.2f} kN")
        c3.metric("Reacción R3", f"{reacciones[2]:.2f} kN")
        c4.metric("Determinante det(A)", f"{det_A:.2f}")

        mostrar_motor(
            que_hace="Almacena matrices en memoria contigua (C) y resuelve sistemas lineales sin despejar ecuaciones a mano.",
            procedimiento=f"Verifica que det(A) = {det_A:.2f} ≠ 0 y aplica descomposición LU (np.linalg.solve) para hallar [R1, R2, R3].",
            codigo=f"""import numpy as np
A = np.array({np.round(A, 2).tolist()})
b = np.array({np.round(b, 2).tolist()})
reacciones = np.linalg.solve(A, b)"""
        )
    except np.linalg.LinAlgError:
        st.error("Matriz singular (det(A) = 0): el sistema no tiene solución única. Modifique algún coeficiente.")
# endregion


# region MODULO_3_PANDAS
elif modulo == "3. pandas (Topografía en tablas)":
    st.header("3. `pandas`: Filtrado de Nube de Puntos Topográficos")
    st.markdown("Edite las cotas, agregue nuevos puntos con `+` y mueva la cota de rasante:")

    rasante = st.slider("Cota de rasante del proyecto (m):", 2495.0, 2505.0, 2500.0, 0.1)

    df_base = pd.DataFrame({
        "Punto": ["P1", "P2", "P3", "P4", "P5"],
        "Este_X": [720100.0, 720120.0, 720140.0, 720110.0, 720135.0],
        "Norte_Y": [9680200.0, 9680215.0, 9680205.0, 9680240.0, 9680230.0],
        "Cota_Z": [2501.4, 2498.7, 2502.1, 2499.5, 2500.8]
    })
    df_edit = st.data_editor(df_base, num_rows="dynamic", use_container_width=True)
    df = df_edit.dropna(subset=["Cota_Z"]).copy()

    df["Desnivel_m"] = df["Cota_Z"] - rasante
    df["Movimiento"] = df["Desnivel_m"].apply(lambda z: "CORTE" if z > 0 else "RELLENO")

    st.subheader("Resultado clasificado automáticamente")
    st.dataframe(df, use_container_width=True)

    n_corte = int((df["Desnivel_m"] > 0).sum())
    n_relleno = int((df["Desnivel_m"] <= 0).sum())
    c1, c2 = st.columns(2)
    c1.metric("Puntos en CORTE", f"{n_corte} de {len(df)}")
    c2.metric("Puntos en RELLENO", f"{n_relleno} de {len(df)}")

    mostrar_motor(
        que_hace="Manipula tablas completas (DataFrames) aplicando cálculos y filtros sobre miles de filas sin escribir bucles.",
        procedimiento=f"Resta la rasante ({rasante} m) a los {len(df)} puntos editados, clasifica CORTE/RELLENO y contabiliza cada grupo.",
        codigo=f"""import pandas as pd
df["Desnivel_m"] = df["Cota_Z"] - {rasante}
df["Movimiento"] = df["Desnivel_m"].apply(lambda z: "CORTE" if z > 0 else "RELLENO")
solo_corte = df[df["Desnivel_m"] > 0]"""
    )
# endregion


# region MODULO_4_MATPLOTLIB
elif modulo == "4. matplotlib (Diagramas 2D)":
    st.header("4. `matplotlib`: Diagramas de Cortante $V(x)$ y Momento $M(x)$")

    c1, c2, c3 = st.columns(3)
    L = c1.slider("Luz de la viga L (m):", 2.0, 12.0, 6.0, 0.5)
    tipo_carga = c2.selectbox("Condición de carga:", ["Distribuida uniforme (w)", "Puntual en el centro (P)"])
    invertir_m = c3.checkbox("Invertir eje Y en Momento (convención estructural)", value=True)

    x = np.linspace(0, L, 200)

    if tipo_carga == "Distribuida uniforme (w)":
        w = st.slider("Carga distribuida w (kN/m):", 5.0, 50.0, 15.0, 1.0)
        V = (w * L / 2) - w * x
        M = (w * L * x / 2) - (w * x**2 / 2)
        formula_ltx = rf"V(x) = \frac{{({w})({L})}}{{2}} - {w}x \quad | \quad M(x) = \frac{{({w})({L})x}}{{2}} - \frac{{{w}x^2}}{{2}}"
        desc_carga = f"carga distribuida w={w} kN/m"
    else:
        P = st.slider("Carga puntual central P (kN):", 10.0, 100.0, 40.0, 5.0)
        V = np.where(x < L / 2, P / 2, -P / 2)
        M = np.where(x < L / 2, (P / 2) * x, (P / 2) * (L - x))
        formula_ltx = rf"V_{{max}} = \pm\frac{{{P}}}{{2}} = \pm{P/2:.1f}\text{{ kN}} \quad | \quad M_{{max}} = \frac{{({P})({L})}}{{4}} = {P*L/4:.1f}\text{{ kN\cdot m}}"
        desc_carga = f"carga puntual central P={P} kN"

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 4.5), sharex=True)
    ax1.plot(x, V, color=COLOR_UCACUE, linewidth=2)
    ax1.fill_between(x, V, 0, alpha=0.2, color=COLOR_UCACUE)
    ax1.set_ylabel("Cortante V (kN)")
    ax1.grid(True, linestyle="--")

    ax2.plot(x, M, color="crimson", linewidth=2)
    ax2.fill_between(x, M, 0, alpha=0.2, color="crimson")
    if invertir_m:
        ax2.invert_yaxis()
    ax2.set_xlabel("Posición x (m)")
    ax2.set_ylabel("Momento M (kN·m)")
    ax2.grid(True, linestyle="--")

    plt.tight_layout()
    st.pyplot(fig)

    mostrar_motor(
        que_hace="Construye gráficos técnicos 2D con subejes sincronizados y control total sobre estilos y convenciones de ingeniería.",
        latex=formula_ltx,
        procedimiento=f"Evalúa 200 puntos en L={L} m para {desc_carga}, grafica V(x) y M(x) y aplica inversión de eje Y = {invertir_m}.",
        codigo=f"""import numpy as np, matplotlib.pyplot as plt
x = np.linspace(0, {L}, 200)
fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True)
ax1.plot(x, V); ax2.plot(x, M)
if {invertir_m}: ax2.invert_yaxis()"""
    )
# endregion


# region MODULO_5_PLOTLY
elif modulo == "5. plotly (Terreno 3D)":
    st.header("5. `plotly`: Modelo Digital de Terreno 3D Interactivo")

    c1, c2, c3, c4 = st.columns(4)
    lado = c1.slider("Extensión del terreno (m):", 20, 100, 50, 10)
    cota_base = c2.number_input("Cota base (msnm):", value=2500.0, step=10.0)
    amplitud = c3.slider("Rugosidad del relieve (m):", 0.5, 12.0, 3.0, 0.5)
    paleta = c4.selectbox("Paleta topográfica:", ["Earth", "Viridis", "Cividis", "Portland"])

    x = np.linspace(0, lado, 30)
    y = np.linspace(0, lado, 30)
    X, Y = np.meshgrid(x, y)
    Z = cota_base + amplitud * np.sin(X / 8) + (amplitud / 2) * np.cos(Y / 10)

    fig = go.Figure(data=[go.Surface(z=Z, x=X, y=Y, colorscale=paleta)])
    fig.update_layout(
        height=460,
        scene=dict(xaxis_title="Este (m)", yaxis_title="Norte (m)", zaxis_title="Cota (m)")
    )
    st.plotly_chart(fig, use_container_width=True)

    mostrar_motor(
        que_hace="Renderiza superficies 3D interactivas en el navegador usando WebGL para rotar, hacer zoom e inspeccionar cotas.",
        procedimiento=f"Genera una malla de {lado}x{lado} m (900 vértices) sobre cota base {cota_base} m con relieve ±{amplitud} m y paleta '{paleta}'.",
        codigo=f"""import plotly.graph_objects as go
X, Y = np.meshgrid(np.linspace(0, {lado}, 30), np.linspace(0, {lado}, 30))
Z = {cota_base} + {amplitud} * np.sin(X / 8) + ({amplitud} / 2) * np.cos(Y / 10)
fig = go.Figure(data=[go.Surface(z=Z, x=X, y=Y, colorscale="{paleta}")])"""
    )
# endregion


# region MODULO_6_SCIPY
elif modulo == "6. scipy (Área de lote irregular)":
    st.header("6. `scipy`: Área y Perímetro de un Lote (Edición de Hitos)")
    st.markdown("Edite las coordenadas, agregue filas con `+` o elimine puntos para recalcular el lindero:")

    df_inicial = pd.DataFrame({
        "X (m)": [0.0, 18.0, 22.0, 10.0, 1.0, 9.0],
        "Y (m)": [0.0, 2.0, 15.0, 20.0, 14.0, 8.0]
    })
    df_editado = st.data_editor(df_inicial, num_rows="dynamic", use_container_width=True)
    hitos = df_editado.dropna().to_numpy(dtype=float)

    if len(hitos) >= 3:
        try:
            hull = ConvexHull(hitos)
            c1, c2 = st.columns(2)
            c1.metric("Área del terreno", f"{hull.volume:.2f} m²")
            c2.metric("Perímetro del lindero", f"{hull.area:.2f} m")

            fig, ax = plt.subplots(figsize=(6, 3.5))
            ax.plot(hitos[:, 0], hitos[:, 1], "o", color=COLOR_UCACUE, label="Hitos medidos")
            for simplex in hull.simplices:
                ax.plot(hitos[simplex, 0], hitos[simplex, 1], "r-")
            ax.set_aspect("equal"); ax.grid(True); ax.legend()
            st.pyplot(fig)

            mostrar_motor(
                que_hace="Envuelve dinámicamente cualquier nube de puntos editada por el usuario (descartando puntos interiores).",
                procedimiento=f"Recibe {len(hitos)} puntos desde la tabla editable, construye el polígono convexo y extrae área ({hull.volume:.2f} m²) y perímetro ({hull.area:.2f} m).",
                codigo=f"""from scipy.spatial import ConvexHull
hitos = df_editado.dropna().to_numpy()  # {len(hitos)} puntos activos
hull = ConvexHull(hitos)
area, perimetro = hull.volume, hull.area"""
            )
        except Exception as e:
            st.error(f"No se pudo formar un polígono válido (verifique que los puntos no sean colineales): {e}")
    else:
        st.warning("Ingrese al menos 3 puntos no colineales para formar un polígono.")
# endregion


# region MODULO_7_SYMPY
elif modulo == "7. sympy (Derivadas y ecuaciones)":
    st.header("7. `sympy`: Cálculo Simbólico Editable ($V(x) = \\frac{dM}{dx}$)")
    st.markdown("Escriba cualquier ecuación de momento en función de `x` (puede usar `w`, `L` o números). Use `**` para potencias.")

    expr_texto = st.text_input(
        "Ecuación de Momento M(x):",
        value="(w * L * x) / 2 - (w * x**2) / 2"
    )

    try:
        x, w, L = sp.symbols("x w L")
        M_x = sp.sympify(expr_texto, locals={"x": x, "w": w, "L": L})
        V_x = sp.diff(M_x, x)
        raices = sp.solve(V_x, x)

        st.write("**Momento ingresado $M(x)$:**"); st.latex(sp.latex(M_x))
        st.write("**Derivada exacta — Cortante $V(x)$:**"); st.latex(sp.latex(V_x))
        st.write("**Puntos de Momento Máximo ($V(x) = 0$):**")
        if raices:
            st.latex(" , \\quad ".join([f"x = {sp.latex(r)}" for r in raices]))
        else:
            st.info("No existen puntos críticos reales donde V(x) = 0.")

        mostrar_motor(
            que_hace="Interpreta texto algebraico con sp.sympify(), deriva simbólicamente y despeja raíces exactas.",
            procedimiento=f"1) Parsea '{expr_texto}'. 2) Deriva respecto a x. 3) Resuelve V(x) = 0 encontrando {len(raices)} solución(es).",
            codigo=f"""import sympy as sp
x, w, L = sp.symbols("x w L")
M_x = sp.sympify("{expr_texto}")
V_x = sp.diff(M_x, x)
x_critico = sp.solve(V_x, x)"""
        )
    except Exception as e:
        st.error(f"Error de sintaxis en la ecuación (recuerde usar `*` para multiplicar, ej. `2*x**2`): {e}")
# endregion


# region MODULO_8_OPENPYXL
elif modulo == "8. openpyxl (Planilla Excel)":
    st.header("8. `openpyxl`: Generador Automático de Planilla (.xlsx)")
    st.markdown("Edite rubros, cantidades o precios y agregue filas con `+`; el Excel se generará con fórmulas reales:")

    df_presup = pd.DataFrame({
        "Rubro": ["Hormigón en Zapatas", "Hormigón en Columnas", "Hormigón en Vigas"],
        "Cantidad": [12, 16, 10],
        "Vol. Unit (m3)": [1.45, 0.48, 0.90],
        "Precio Unit ($)": [115.0, 125.0, 120.0]
    })
    df_p_edit = st.data_editor(df_presup, num_rows="dynamic", use_container_width=True).dropna()

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Presupuesto"
    ws.append(["Rubro", "Cantidad", "Vol. Unit (m3)", "Precio Unit ($)", "Subtotal ($)"])

    total_est = 0.0
    for idx, row in enumerate(df_p_edit.itertuples(index=False), start=2):
        ws.append([row[0], float(row[1]), float(row[2]), float(row[3]), f"=B{idx}*C{idx}*D{idx}"])
        total_est += float(row[1]) * float(row[2]) * float(row[3])

    ultima_fila = len(df_p_edit) + 1
    ws.append(["TOTAL GENERAL", "", "", "", f"=SUM(E2:E{ultima_fila})"])

    buffer_excel = io.BytesIO()
    wb.save(buffer_excel)
    buffer_excel.seek(0)

    st.metric("Total estimado de la planilla", f"${total_est:,.2f}")
    st.download_button(
        "Descargar Planilla Excel (.xlsx)",
        data=buffer_excel,
        file_name="planilla_hormigon.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    mostrar_motor(
        que_hace="Construye un libro Excel nativo (.xlsx) inyectando fórmulas dinámicas que Excel recalcula al abrirse.",
        procedimiento=f"Recorre los {len(df_p_edit)} rubros editados, escribe '=B*C*D' en cada fila y agrega '=SUM(E2:E{ultima_fila})' al final.",
        codigo=f"""import openpyxl
wb = openpyxl.Workbook(); ws = wb.active
# Por cada rubro se inserta la fórmula =B{{fila}}*C{{fila}}*D{{fila}}
ws.append(["TOTAL GENERAL", "", "", "", "=SUM(E2:E{ultima_fila})"])"""
    )
# endregion


# region MODULO_9_SQLITE3
elif modulo == "9. sqlite3 (Base de datos de obra)":
    st.header("9. `sqlite3`: Registro Persistente de Ensayos")

    conn = sqlite3.connect("obra_clase.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS ensayos (id INTEGER PRIMARY KEY AUTOINCREMENT, elemento TEXT, fc_mpa REAL)")

    umbral = st.slider("Resistencia mínima exigida f'c (MPa):", 14.0, 35.0, 21.0, 0.5)

    with st.form("form_ensayo"):
        c1, c2 = st.columns(2)
        elemento = c1.text_input("Elemento estructural:", "Columna C1")
        fc = c2.number_input("Resistencia obtenida f'c (MPa):", min_value=5.0, value=22.5, step=0.5)
        if st.form_submit_button("Guardar en Base de Datos"):
            cursor.execute("INSERT INTO ensayos (elemento, fc_mpa) VALUES (?, ?)", (elemento, fc))
            conn.commit()
            st.success("Guardado en obra_clase.db")

    df_db = pd.read_sql_query("SELECT * FROM ensayos", conn)
    df_fallas = pd.read_sql_query("SELECT * FROM ensayos WHERE fc_mpa < ?", conn, params=(umbral,))

    if st.button("Vaciar tabla de pruebas"):
        cursor.execute("DELETE FROM ensayos")
        conn.commit()
        st.rerun()

    conn.close()

    c1, c2 = st.columns(2)
    with c1:
        st.subheader("Todos los registros")
        st.dataframe(df_db, use_container_width=True)
    with c2:
        st.subheader(f"Rechazados (< {umbral} MPa)")
        st.dataframe(df_fallas, use_container_width=True)

    mostrar_motor(
        que_hace="Almacena registros permanentes en un archivo local .db y ejecuta consultas SQL de filtrado en tiempo real.",
        procedimiento=f"Inserta nuevos cilindros en 'obra_clase.db' y filtra con 'WHERE fc_mpa < {umbral}' ({len(df_fallas)} muestras bajo norma).",
        codigo=f"""import sqlite3
conn = sqlite3.connect("obra_clase.db")
cursor = conn.cursor()
cursor.execute("SELECT * FROM ensayos WHERE fc_mpa < ?", ({umbral},))"""
    )
# endregion


# region MODULO_10_FPDF2
elif modulo == "10. fpdf2 (Memoria en PDF)":
    st.header("10. `fpdf2`: Emisión de Memoria de Cálculo (.pdf)")

    c1, c2 = st.columns(2)
    proyecto = c1.text_input("Nombre del Proyecto:", "Edificio Académico UCACUE")
    autor = c2.text_input("Responsable técnico:", "Ing. Estudiante Civil")

    c3, c4 = st.columns(2)
    L = c3.number_input("Luz de viga L (m):", min_value=1.0, value=6.0, step=0.5)
    w = c4.number_input("Carga distribuida w (kN/m):", min_value=1.0, value=15.0, step=1.0)
    notas = st.text_area("Observaciones técnicas para la memoria:", "Viga simplemente apoyada verificada bajo carga de servicio.")

    V_max = (w * L) / 2
    M_max = (w * L**2) / 8

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, "MEMORIA DE CALCULO ESTRUCTURAL", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.ln(4)
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 8, f"Proyecto: {proyecto}", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Responsable: {autor}", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Luz libre (L): {L:.2f} m | Carga (w): {w:.2f} kN/m", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Cortante Maximo (Vmax): {V_max:.2f} kN", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Momento Maximo (Mmax): {M_max:.2f} kN*m", new_x="LMARGIN", new_y="NEXT")
    pdf.ln(3)
    pdf.multi_cell(0, 7, f"Observaciones: {notas}")

    st.download_button(
        "Descargar Memoria (.pdf)",
        data=bytes(pdf.output()),
        file_name="memoria_calculo.pdf",
        mime="application/pdf"
    )

    mostrar_motor(
        que_hace="Maqueta y compila un documento PDF vectorial desde cero (encabezados, celdas, párrafos multilínea).",
        procedimiento=f"Compila los datos editados del proyecto '{proyecto}' (Vmax={V_max:.2f} kN, Mmax={M_max:.2f} kN·m) y los exporta en bytes.",
        codigo=f"""from fpdf import FPDF
pdf = FPDF(); pdf.add_page()
pdf.set_font("Helvetica", "B", 14)
pdf.cell(0, 10, "MEMORIA DE CALCULO ESTRUCTURAL", new_x="LMARGIN", new_y="NEXT", align="C")
pdf.cell(0, 8, "Momento Maximo: {M_max:.2f} kN*m", new_x="LMARGIN", new_y="NEXT")"""
    )
# endregion


# region MODULO_11_EZDXF
elif modulo == "11. ezdxf (Plano CAD automático)":
    st.header("11. `ezdxf`: Dibujo Automático de Zapata en AutoCAD (.dxf)")

    c1, c2, c3, c4 = st.columns(4)
    B = c1.number_input("Base zapata B (m):", min_value=0.8, value=2.0, step=0.2)
    L_zap = c2.number_input("Largo zapata L (m):", min_value=0.8, value=2.5, step=0.2)
    col_b = c3.number_input("Ancho columna (m):", min_value=0.2, max_value=1.5, value=0.4, step=0.05)
    col_h = c4.number_input("Largo columna (m):", min_value=0.2, max_value=1.5, value=0.4, step=0.05)

    doc = ezdxf.new("R2010")
    msp = doc.modelspace()
    msp.add_lwpolyline([(0, 0), (B, 0), (B, L_zap), (0, L_zap)], close=True)
    cx, cy = B / 2, L_zap / 2
    msp.add_lwpolyline([
        (cx - col_b / 2, cy - col_h / 2),
        (cx + col_b / 2, cy - col_h / 2),
        (cx + col_b / 2, cy + col_h / 2),
        (cx - col_b / 2, cy + col_h / 2)
    ], close=True)

    fig, ax = plt.subplots(figsize=(5, 3.5))
    ax.plot([0, B, B, 0, 0], [0, 0, L_zap, L_zap, 0], color=COLOR_UCACUE, linewidth=2, label="Zapata")
    ax.plot([cx-col_b/2, cx+col_b/2, cx+col_b/2, cx-col_b/2, cx-col_b/2],
            [cy-col_h/2, cy-col_h/2, cy+col_h/2, cy+col_h/2, cy-col_h/2], "r-", linewidth=2, label="Columna")
    ax.set_aspect("equal"); ax.grid(True); ax.legend()
    st.pyplot(fig)

    stream = io.StringIO(); doc.write(stream)
    st.download_button(
        "Descargar Plano CAD (.dxf)",
        data=stream.getvalue().encode("utf-8"),
        file_name="zapata_automatica.dxf",
        mime="application/dxf"
    )

    mostrar_motor(
        que_hace="Escribe entidades vectoriales (polilíneas cerradas) en formato DXF compatible con AutoCAD y Civil 3D.",
        procedimiento=f"Traza la zapata de {B}x{L_zap} m y centra la columna de {col_b}x{col_h} m en ({cx:.2f}, {cy:.2f}).",
        codigo=f"""import ezdxf
doc = ezdxf.new("R2010"); msp = doc.modelspace()
msp.add_lwpolyline([(0, 0), ({B}, 0), ({B}, {L_zap}), (0, {L_zap})], close=True)"""
    )
# endregion


# region MODULO_12_SHAPELY
elif modulo == "12. shapely (Intersección de predios)":
    st.header("12. `shapely`: Retiro Municipal y Área Útil de Construcción")
    st.markdown("Edite los vértices del lote en sentido antihorario y ajuste el retiro municipal:")

    retiro = st.slider("Retiro municipal obligatorio (m):", 0.0, 5.0, 2.0, 0.5)
    df_lote = pd.DataFrame({
        "X (m)": [0.0, 20.0, 22.0, 2.0],
        "Y (m)": [0.0, 0.0, 15.0, 14.0]
    })
    df_lote_edit = st.data_editor(df_lote, num_rows="dynamic", use_container_width=True).dropna()

    if len(df_lote_edit) >= 3:
        coords = list(zip(df_lote_edit["X (m)"], df_lote_edit["Y (m)"]))
        lote = Polygon(coords)

        if lote.is_valid:
            area_util = lote.buffer(-retiro)
            c1, c2 = st.columns(2)
            c1.metric("Área Total del Lote", f"{lote.area:.2f} m²")
            c2.metric("Área Útil Construible", f"{area_util.area:.2f} m²")

            fig, ax = plt.subplots(figsize=(6, 3.5))
            x_l, y_l = lote.exterior.xy
            ax.plot(x_l, y_l, color="black", linewidth=2, label="Lindero Total")
            if not area_util.is_empty and area_util.geom_type == "Polygon":
                x_u, y_u = area_util.exterior.xy
                ax.fill(x_u, y_u, alpha=0.35, color=COLOR_UCACUE, label="Área Construible")
            ax.set_aspect("equal"); ax.grid(True); ax.legend()
            st.pyplot(fig)

            mostrar_motor(
                que_hace="Realiza operaciones geométricas booleanas y desfases (buffers) exactos sobre polígonos catastrales.",
                procedimiento=f"Construye el polígono con {len(coords)} vértices ({lote.area:.2f} m²) y aplica buffer(-{retiro}) obteniendo {area_util.area:.2f} m² útiles.",
                codigo=f"""from shapely.geometry import Polygon
lote = Polygon({coords})
area_util = lote.buffer(-{retiro})"""
            )
        else:
            st.error("El polígono se auto-intersecta. Ordene los vértices en sentido horario o antihorario.")
    else:
        st.warning("Ingrese al menos 3 vértices para formar un predio.")
# endregion


# region MODULO_13_ANASTRUCT
elif modulo == "13. anastruct (Análisis estructural 2D)":
    st.header("13. `anastruct`: Pórtico 2D Paramétrico (Elementos Finitos)")

    c1, c2, c3, c4, c5 = st.columns(5)
    L_p = c1.slider("Luz L (m):", 2.0, 10.0, 5.0, 0.5)
    H_p = c2.slider("Altura H (m):", 2.0, 6.0, 3.0, 0.5)
    carga_w = c3.slider("Carga w (kN/m):", 5.0, 50.0, 15.0, 5.0)
    apoyo = c4.selectbox("Apoyo bases:", ["Empotrado", "Articulado"])
    diagrama = c5.selectbox("Diagrama:", ["Momento Flector", "Fuerza Cortante", "Fuerza Axial", "Deformada"])

    ss = SystemElements()
    ss.add_element(location=[[0, 0], [0, H_p]])
    ss.add_element(location=[[0, H_p], [L_p, H_p]])
    ss.add_element(location=[[L_p, H_p], [L_p, 0]])

    if apoyo == "Empotrado":
        ss.add_support_fixed(node_id=1)
        ss.add_support_fixed(node_id=4)
    else:
        ss.add_support_hinged(node_id=1)
        ss.add_support_hinged(node_id=4)

    ss.q_load(q=-carga_w, element_id=2)
    ss.solve()

    if diagrama == "Momento Flector":
        fig = ss.show_bending_moment(show=False)
    elif diagrama == "Fuerza Cortante":
        fig = ss.show_shear_force(show=False)
    elif diagrama == "Fuerza Axial":
        fig = ss.show_axial_force(show=False)
    else:
        fig = ss.show_displacement(show=False)

    st.pyplot(fig)

    mostrar_motor(
        que_hace="Ensambla y resuelve la matriz de rigidez global de estructuras 2D hiperestáticas mediante Elementos Finitos.",
        procedimiento=f"Pórtico de L={L_p} m, H={H_p} m con bases en modo '{apoyo}' bajo -{carga_w} kN/m. Visualizando: {diagrama}.",
        codigo=f"""from anastruct import SystemElements
ss = SystemElements()
ss.add_element([[0, 0], [0, {H_p}]]); ss.add_element([[0, {H_p}], [{L_p}, {H_p}]]); ss.add_element([[{L_p}, {H_p}], [{L_p}, 0]])
# Apoyos: {apoyo} | Diagrama: {diagrama}
ss.q_load(q=-{carga_w}, element_id=2)
ss.solve()"""
    )
# endregion


# region MODULO_14_SCIKIT_LEARN
elif modulo == "14. scikit-learn (Predicción de f'c)":
    st.header("14. `scikit-learn`: Inteligencia Artificial para Predecir $f'_c$")
    st.markdown("Edite los ensayos históricos de laboratorio y mueva el deslizador para predecir una nueva dosificación:")

    df_lab = pd.DataFrame({
        "Relacion a/c": [0.40, 0.45, 0.50, 0.55, 0.60, 0.65],
        "f'c (MPa)": [38.0, 33.5, 29.0, 25.0, 21.5, 18.0]
    })
    df_lab_edit = st.data_editor(df_lab, num_rows="dynamic", use_container_width=True).dropna()

    if len(df_lab_edit) >= 2:
        X_ac = df_lab_edit[["Relacion a/c"]].to_numpy(dtype=float)
        y_fc = df_lab_edit["f'c (MPa)"].to_numpy(dtype=float)

        modelo = LinearRegression().fit(X_ac, y_fc)
        ac_nuevo = st.slider("Relación Agua/Cemento (a/c) a predecir:", 0.30, 0.75, 0.48, 0.01)
        fc_predicho = modelo.predict([[ac_nuevo]])[0]
        r2 = modelo.score(X_ac, y_fc)

        c1, c2 = st.columns(2)
        c1.metric("Resistencia Predicha f'c (28 días)", f"{fc_predicho:.2f} MPa")
        c2.metric("Ajuste del modelo (R²)", f"{r2:.4f}")

        fig, ax = plt.subplots(figsize=(6, 3.5))
        ax.scatter(X_ac, y_fc, color=COLOR_UCACUE, label="Ensayos editados")
        x_linea = np.linspace(X_ac.min(), X_ac.max(), 50).reshape(-1, 1)
        ax.plot(x_linea, modelo.predict(x_linea), color="red", label="Recta aprendida")
        ax.scatter([ac_nuevo], [fc_predicho], color="green", s=120, zorder=5, label="Predicción")
        ax.set_xlabel("Relación a/c"); ax.set_ylabel("f'c (MPa)"); ax.grid(True); ax.legend()
        st.pyplot(fig)

        mostrar_motor(
            que_hace="Ajusta modelos de Machine Learning a partir de datos reales editables para predecir comportamientos nuevos.",
            latex=rf"f'_c \approx {modelo.coef_[0]:.2f}\,(a/c) + {modelo.intercept_:.2f} \quad (R^2 = {r2:.4f})",
            procedimiento=f"Entrena una regresión lineal con {len(df_lab_edit)} ensayos y evalúa la ecuación en a/c = {ac_nuevo}.",
            codigo=f"""from sklearn.linear_model import LinearRegression
modelo = LinearRegression().fit(X_ac, y_fc)
fc_predicho = modelo.predict([[{ac_nuevo}]])[0]"""
        )
    else:
        st.warning("Ingrese al menos 2 ensayos de laboratorio para entrenar el modelo.")
# endregion


# region MODULO_15_STREAMLIT
elif modulo == "15. streamlit (Controles de interfaz)":
    st.header("15. `streamlit`: Anatomía de la Vitrina Comercial")
    st.markdown("Pruebe todos los controles de entrada y observe cómo reaccionan las alertas en tiempo real:")

    c1, c2 = st.columns(2)
    proyecto_st = c1.text_input("Nombre de la obra:", "Puente Vehicular Cuenca")
    tipo_suelo = c2.radio("Tipo de suelo:", ["Roca", "Suelo Firme", "Arcilla Blanda"], horizontal=True)

    c3, c4 = st.columns(2)
    incluir_sismo = c3.checkbox("Considerar carga sísmica", value=True)
    fs = c4.select_slider("Factor de seguridad:", options=[1.2, 1.4, 1.6, 2.0], value=1.6)

    if tipo_suelo == "Arcilla Blanda" and incluir_sismo:
        st.warning(f"Obra '{proyecto_st}': Suelo crítico con sismo activo. Factor seleccionado: {fs}")
    else:
        st.success(f"Obra '{proyecto_st}': Configuración estándar ({tipo_suelo} | FS = {fs})")

    mostrar_motor(
        que_hace="Re-ejecuta el script de arriba hacia abajo ante cada interacción y actualiza la interfaz web sin escribir HTML/JS.",
        procedimiento=f"Lee el estado actual (obra='{proyecto_st}', suelo='{tipo_suelo}', sismo={incluir_sismo}, fs={fs}) y dispara la alerta correspondiente.",
        codigo=f"""import streamlit as st
proyecto = st.text_input("Nombre de la obra:", "{proyecto_st}")
tipo_suelo = st.radio("Tipo de suelo:", ["Roca", "Suelo Firme", "Arcilla Blanda"])
incluir_sismo = st.checkbox("Considerar carga sísmica", value={incluir_sismo})
fs = st.select_slider("Factor de seguridad:", options=[1.2, 1.4, 1.6, 2.0])"""
    )
# endregion