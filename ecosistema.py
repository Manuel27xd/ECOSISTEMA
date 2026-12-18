# region IMPORTACIONES_Y_CONFIGURACION
import streamlit as st

import math
import sqlite3
import io

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
from scipy.spatial import ConvexHull
import sympy as sp
import openpyxl
from fpdf import FPDF

import ezdxf
from shapely.geometry import Polygon
from anastruct import SystemElements
from sklearn.linear_model import LinearRegression

COLOR_UCACUE = "#003366"
ACENTO_UCACUE = "#C59B27"

st.set_page_config(
    page_title="Universidad Católica de Cuenca — Arsenal Python",
    layout="wide"
)

# CSS acotado sin envolver encabezados en HTML mutables
st.markdown(
    f"""
    <style>
        html, body, [data-testid="stAppViewContainer"] {{
            translate: no;
        }}
        [data-testid="stSidebar"] {{
            border-right: 4px solid {COLOR_UCACUE};
        }}
        div[data-testid="stMetric"] {{
            border-left: 4px solid {COLOR_UCACUE};
            padding-left: 0.65rem;
        }}
        .stButton > button, .stDownloadButton > button {{
            border-color: {COLOR_UCACUE};
        }}
        hr {{
            border-top-color: {ACENTO_UCACUE};
        }}
    </style>
    """,
    unsafe_allow_html=True
)

# Encabezado institucional nativo al inicio
with st.container(border=True):
    st.caption("Universidad Católica de Cuenca · Facultad de Ingeniería, Industria y Construcción")
    st.title("Universidad Católica de Cuenca — Arsenal Python (15 Librerías Editables)")
# endregion


# region FUNCION_TRANSPARENCIA_DOCENTE
def mostrar_motor(que_hace: str, procedimiento: str, codigo: str, latex: str = None):
    st.divider()
    with st.expander("Ver proceso interno y código ejecutado", expanded=False):
        st.markdown(f"**Rol de la librería:** {que_hace}")
        if latex:
            st.latex(latex)
        st.info(f"**Proceso paso a paso:** {procedimiento}")
        st.code(codigo, language="python")
# endregion


# region MENU_LATERAL
st.sidebar.caption("Universidad Católica de Cuenca")
st.sidebar.header("Arsenal del Ingeniero Civil")
st.sidebar.markdown("Seleccione una librería en orden progresivo:")

MODULOS = [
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

modulo = st.sidebar.selectbox("Módulo activo:", MODULOS, key="modulo_activo")
# endregion


# region MODULO_1_MATH
if modulo == MODULOS[0]:
    st.header("1. `math`: Descomposición de Fuerzas en un Tensor")
    col1, col2 = st.columns(2)
    F = col1.number_input("Fuerza en el cable F (kN):", min_value=0.1, value=85.0, step=5.0, key="m1_f")
    angulo_deg = col2.slider("Ángulo de inclinación θ (°):", min_value=0, max_value=90, value=35, key="m1_ang")

    angulo_rad = math.radians(angulo_deg)
    Fx = F * math.cos(angulo_rad)
    Fy = F * math.sin(angulo_rad)

    m1, m2, m3 = st.columns(3)
    m1.metric("Componente Horizontal (Fx)", f"{Fx:.2f} kN")
    m2.metric("Componente Vertical (Fy)", f"{Fy:.2f} kN")
    m3.metric("Verificación √(Fx² + Fy²)", f"{math.hypot(Fx, Fy):.2f} kN")

    mostrar_motor(
        que_hace="Evalúa funciones trigonométricas y geométricas escalares.",
        latex=rf"F_x = {F:.2f}\cos({angulo_deg}^\circ) = {Fx:.2f}\text{{ kN}} \quad | \quad F_y = {F:.2f}\sin({angulo_deg}^\circ) = {Fy:.2f}\text{{ kN}}",
        procedimiento=f"Convierte {angulo_deg}° a {angulo_rad:.4f} rad y calcula Fx, Fy y la resultante.",
        codigo=f"angulo_rad = math.radians({angulo_deg})\nFx = {F} * math.cos(angulo_rad)\nFy = {F} * math.sin(angulo_rad)"
    )

# region MODULO_2_NUMPY
elif modulo == MODULOS[1]:
    st.header("2. `numpy`: Resolución de Sistemas de Ecuaciones")
    df_sistema = pd.DataFrame({
        "Coef. R1": [2.0, 1.0, 1.0],
        "Coef. R2": [1.0, -3.0, 1.0],
        "Coef. R3": [-1.0, 2.0, 1.0],
        "Carga b (kN)": [10.0, 5.0, 12.0]
    }, index=["Ecuación 1", "Ecuación 2", "Ecuación 3"])

    df_edit = st.data_editor(df_sistema, width="stretch", key="m2_editor")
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
            que_hace="Resuelve sistemas lineales mediante álgebra matricial.",
            procedimiento=f"Verifica det(A) = {det_A:.2f} y resuelve A·x = b.",
            codigo="reacciones = np.linalg.solve(A, b)"
        )
    except np.linalg.LinAlgError:
        st.error("Matriz singular (det(A) = 0): modifique algún coeficiente.")

# region MODULO_3_PANDAS
elif modulo == MODULOS[2]:
    st.header("3. `pandas`: Filtrado de Nube de Puntos Topográficos")
    rasante = st.slider("Cota de rasante del proyecto (m):", 2495.0, 2505.0, 2500.0, 0.1, key="m3_ras")
    df_base = pd.DataFrame({
        "Punto": ["P1", "P2", "P3", "P4", "P5"],
        "Este_X": [720100.0, 720120.0, 720140.0, 720110.0, 720135.0],
        "Norte_Y": [9680200.0, 9680215.0, 9680205.0, 9680240.0, 9680230.0],
        "Cota_Z": [2501.4, 2498.7, 2502.1, 2499.5, 2500.8]
    })
    df_edit = st.data_editor(df_base, num_rows="dynamic", width="stretch", key="m3_editor")
    df = df_edit.dropna(subset=["Cota_Z"]).copy()
    df["Desnivel_m"] = df["Cota_Z"] - rasante
    df["Movimiento"] = np.where(df["Desnivel_m"] > 0, "CORTE", "RELLENO")

    st.dataframe(df, width="stretch", key="m3_tabla")
    c1, c2 = st.columns(2)
    c1.metric("Puntos en CORTE", f"{int((df['Desnivel_m'] > 0).sum())} de {len(df)}")
    c2.metric("Puntos en RELLENO", f"{int((df['Desnivel_m'] <= 0).sum())} de {len(df)}")
    mostrar_motor(
        que_hace="Clasifica cotas en columnas vectorizadas.",
        procedimiento=f"Compara Cota_Z contra {rasante} m.",
        codigo='df["Movimiento"] = np.where(df["Desnivel_m"] > 0, "CORTE", "RELLENO")'
    )

# region MODULO_4_MATPLOTLIB
elif modulo == MODULOS[3]:
    st.header("4. `matplotlib`: Diagramas de Cortante V(x) y Momento M(x)")
    c1, c2, c3 = st.columns(3)
    L = c1.slider("Luz de la viga L (m):", 2.0, 12.0, 6.0, 0.5, key="m4_l")
    tipo_carga = c2.selectbox("Condición de carga:", ["Distribuida uniforme (w)", "Puntual en el centro (P)"], key="m4_tipo")
    invertir_m = c3.checkbox("Invertir eje Y en Momento", value=True, key="m4_inv")

    x = np.linspace(0, L, 200)
    if tipo_carga == "Distribuida uniforme (w)":
        w = st.slider("Carga distribuida w (kN/m):", 5.0, 50.0, 15.0, 1.0, key="m4_w")
        V = (w * L / 2) - w * x
        M = (w * L * x / 2) - (w * x**2 / 2)
    else:
        P = st.slider("Carga puntual central P (kN):", 10.0, 100.0, 40.0, 5.0, key="m4_p")
        V = np.where(x < L / 2, P / 2, -P / 2)
        M = np.where(x < L / 2, (P / 2) * x, (P / 2) * (L - x))

    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(8, 4.5), sharex=True)
    ax1.plot(x, V, color=COLOR_UCACUE, linewidth=2)
    ax1.fill_between(x, V, 0, alpha=0.2, color=COLOR_UCACUE)
    ax1.set_ylabel("Cortante V (kN)")
    ax1.grid(True, linestyle="--")

    ax2.plot(x, M, color=ACENTO_UCACUE, linewidth=2)
    ax2.fill_between(x, M, 0, alpha=0.22, color=ACENTO_UCACUE)
    if invertir_m:
        ax2.invert_yaxis()
    ax2.set_xlabel("Posición x (m)")
    ax2.set_ylabel("Momento M (kN·m)")
    ax2.grid(True, linestyle="--")

    plt.tight_layout()
    st.pyplot(fig, clear_figure=True)
    plt.close(fig)

    mostrar_motor(
        que_hace="Grafica diagramas 2D con ejes sincronizados.",
        procedimiento=f"Evalúa 200 puntos en L={L} m.",
        codigo="fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True)"
    )

# region MODULO_5_PLOTLY
elif modulo == MODULOS[4]:
    st.header("5. `plotly`: Modelo Digital de Terreno 3D Interactivo")
    c1, c2, c3, c4 = st.columns(4)
    lado = c1.slider("Extensión (m):", 20, 100, 50, 10, key="m5_lado")
    cota_base = c2.number_input("Cota base (msnm):", value=2500.0, step=10.0, key="m5_cota")
    amplitud = c3.slider("Relieve (m):", 0.5, 12.0, 3.0, 0.5, key="m5_amp")
    paleta = c4.selectbox("Paleta:", ["Earth", "Viridis", "Cividis", "Portland"], key="m5_pal")

    x = np.linspace(0, lado, 30)
    y = np.linspace(0, lado, 30)
    X, Y = np.meshgrid(x, y)
    Z = cota_base + amplitud * np.sin(X / 8) + (amplitud / 2) * np.cos(Y / 10)

    fig = go.Figure(data=[go.Surface(z=Z, x=X, y=Y, colorscale=paleta)])
    fig.update_layout(height=450)
    st.plotly_chart(fig, width="stretch", key="m5_chart")
    mostrar_motor(
        que_hace="Renderiza superficies 3D interactivas.",
        procedimiento=f"Genera malla de {lado}x{lado} m.",
        codigo="fig = go.Figure(data=[go.Surface(z=Z, x=X, y=Y)])"
    )

# region MODULO_6_SCIPY
elif modulo == MODULOS[5]:
    st.header("6. `scipy`: Área y Perímetro de un Lote")
    df_inicial = pd.DataFrame({
        "X (m)": [0.0, 18.0, 22.0, 10.0, 1.0, 9.0],
        "Y (m)": [0.0, 2.0, 15.0, 20.0, 14.0, 8.0]
    })
    df_editado = st.data_editor(df_inicial, num_rows="dynamic", width="stretch", key="m6_editor")
    hitos = df_editado.dropna().to_numpy(dtype=float)

    if len(hitos) >= 3:
        try:
            hull = ConvexHull(hitos)
            c1, c2 = st.columns(2)
            c1.metric("Área del terreno", f"{hull.volume:.2f} m²")
            c2.metric("Perímetro del lindero", f"{hull.area:.2f} m")

            fig, ax = plt.subplots(figsize=(6, 3.5))
            ax.plot(hitos[:, 0], hitos[:, 1], "o", color=COLOR_UCACUE, label="Hitos")
            for simplex in hull.simplices:
                ax.plot(hitos[simplex, 0], hitos[simplex, 1], color=ACENTO_UCACUE)
            ax.set_aspect("equal")
            ax.grid(True)
            ax.legend()
            st.pyplot(fig, clear_figure=True)
            plt.close(fig)
            mostrar_motor(
                que_hace="Calcula envolvente convexa sobre coordenadas.",
                procedimiento=f"Procesa {len(hitos)} hitos.",
                codigo="hull = ConvexHull(hitos)"
            )
        except Exception as e:
            st.error(f"No se pudo formar un polígono válido: {e}")
    else:
        st.warning("Ingrese al menos 3 puntos.")

# region MODULO_7_SYMPY
elif modulo == MODULOS[6]:
    st.header("7. `sympy`: Cálculo Simbólico Editable")
    expr_texto = st.text_input("Ecuación M(x):", value="(w * L * x) / 2 - (w * x**2) / 2", key="m7_expr")
    try:
        x, w, L = sp.symbols("x w L")
        M_x = sp.sympify(expr_texto, locals={"x": x, "w": w, "L": L})
        V_x = sp.diff(M_x, x)
        raices = sp.solve(V_x, x)
        st.latex(sp.latex(M_x))
        st.latex(sp.latex(V_x))
        if raices:
            st.latex(" , \\quad ".join([f"x = {sp.latex(r)}" for r in raices]))
        mostrar_motor(
            que_hace="Deriva y resuelve ecuaciones simbólicas.",
            procedimiento="Calcula dM/dx y sus raíces.",
            codigo="V_x = sp.diff(M_x, x)"
        )
    except Exception as e:
        st.error(f"Error de sintaxis: {e}")

# region MODULO_8_OPENPYXL
elif modulo == MODULOS[7]:
    st.header("8. `openpyxl`: Planilla Excel (.xlsx)")
    df_presup = pd.DataFrame({
        "Rubro": ["Hormigón en Zapatas", "Hormigón en Columnas", "Hormigón en Vigas"],
        "Cantidad": [12, 16, 10],
        "Vol. Unit (m3)": [1.45, 0.48, 0.90],
        "Precio Unit ($)": [115.0, 125.0, 120.0]
    })
    df_p_edit = st.data_editor(df_presup, num_rows="dynamic", width="stretch", key="m8_editor").dropna()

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

    st.metric("Total estimado", f"${total_est:,.2f}")
    st.download_button(
        "Descargar Planilla Excel (.xlsx)",
        data=buffer_excel,
        file_name="planilla_hormigon.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        key="m8_dl"
    )
    mostrar_motor(
        que_hace="Genera archivos .xlsx con fórmulas.",
        procedimiento="Inserta fórmulas por fila y suma total.",
        codigo='ws.append(["TOTAL GENERAL", "", "", "", f"=SUM(E2:E{ultima_fila})"])'
    )

# region MODULO_9_SQLITE3
elif modulo == MODULOS[8]:
    st.header("9. `sqlite3`: Base de Datos de Obra")
    umbral = st.slider("Resistencia mínima f'c (MPa):", 14.0, 35.0, 21.0, 0.5, key="m9_umbral")

    with st.form("form_ensayo"):
        c1, c2 = st.columns(2)
        elemento = c1.text_input("Elemento estructural:", "Columna C1", key="m9_elem")
        fc = c2.number_input("Resistencia f'c (MPa):", min_value=5.0, value=22.5, step=0.5, key="m9_fc")
        guardar = st.form_submit_button("Guardar en Base de Datos")

    conn = sqlite3.connect("obra_clase.db")
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS ensayos (id INTEGER PRIMARY KEY AUTOINCREMENT, elemento TEXT, fc_mpa REAL)")

    if guardar:
        cursor.execute("INSERT INTO ensayos (elemento, fc_mpa) VALUES (?, ?)", (elemento, fc))
        conn.commit()
        st.success("Guardado en obra_clase.db")

    if st.button("Vaciar tabla de pruebas", key="m9_clear"):
        cursor.execute("DELETE FROM ensayos")
        conn.commit()

    df_db = pd.read_sql_query("SELECT * FROM ensayos", conn)
    df_fallas = pd.read_sql_query("SELECT * FROM ensayos WHERE fc_mpa < ?", conn, params=(umbral,))
    conn.close()

    c1, c2 = st.columns(2)
    c1.dataframe(df_db, width="stretch", key="m9_all")
    c2.dataframe(df_fallas, width="stretch", key="m9_fail")
    mostrar_motor(
        que_hace="Persiste ensayos en SQLite local.",
        procedimiento=f"Consulta registros menores a {umbral} MPa.",
        codigo='cursor.execute("SELECT * FROM ensayos WHERE fc_mpa < ?", (umbral,))'
    )

# region MODULO_10_FPDF2
elif modulo == MODULOS[9]:
    st.header("10. `fpdf2`: Memoria de Cálculo (.pdf)")
    c1, c2 = st.columns(2)
    proyecto = c1.text_input("Proyecto:", "Universidad Católica de Cuenca", key="m10_proy")
    autor = c2.text_input("Responsable:", "Ing. Estudiante Civil", key="m10_aut")
    c3, c4 = st.columns(2)
    L = c3.number_input("Luz L (m):", min_value=1.0, value=6.0, step=0.5, key="m10_l")
    w = c4.number_input("Carga w (kN/m):", min_value=1.0, value=15.0, step=1.0, key="m10_w")
    notas = st.text_area("Observaciones:", "Viga simplemente apoyada verificada.", key="m10_notas")

    V_max = (w * L) / 2
    M_max = (w * L**2) / 8

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 14)
    pdf.cell(0, 10, "UNIVERSIDAD CATOLICA DE CUENCA", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 8, "MEMORIA DE CALCULO ESTRUCTURAL", new_x="LMARGIN", new_y="NEXT", align="C")
    pdf.set_font("Helvetica", "", 11)
    pdf.cell(0, 8, f"Proyecto: {proyecto}", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Responsable: {autor}", new_x="LMARGIN", new_y="NEXT")
    pdf.cell(0, 8, f"Vmax: {V_max:.2f} kN | Mmax: {M_max:.2f} kN*m", new_x="LMARGIN", new_y="NEXT")
    pdf.multi_cell(0, 7, f"Observaciones: {notas}")

    st.download_button(
        "Descargar Memoria (.pdf)",
        data=bytes(pdf.output()),
        file_name="memoria_calculo.pdf",
        mime="application/pdf",
        key="m10_dl"
    )
    mostrar_motor(
        que_hace="Genera PDF vectorial desde Python.",
        procedimiento="Compila encabezado institucional y resultados.",
        codigo="pdf = FPDF(); pdf.add_page()"
    )

# region MODULO_11_EZDXF
elif modulo == MODULOS[10]:
    st.header("11. `ezdxf`: Plano CAD de Zapata (.dxf)")
    c1, c2, c3, c4 = st.columns(4)
    B = c1.number_input("Base B (m):", min_value=0.8, value=2.0, step=0.2, key="m11_b")
    L_zap = c2.number_input("Largo L (m):", min_value=0.8, value=2.5, step=0.2, key="m11_l")
    col_b = c3.number_input("Ancho col (m):", min_value=0.2, max_value=1.5, value=0.4, step=0.05, key="m11_cb")
    col_h = c4.number_input("Largo col (m):", min_value=0.2, max_value=1.5, value=0.4, step=0.05, key="m11_ch")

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
    ax.plot(
        [cx - col_b / 2, cx + col_b / 2, cx + col_b / 2, cx - col_b / 2, cx - col_b / 2],
        [cy - col_h / 2, cy - col_h / 2, cy + col_h / 2, cy + col_h / 2, cy - col_h / 2],
        color=ACENTO_UCACUE,
        linewidth=2,
        label="Columna"
    )
    ax.set_aspect("equal")
    ax.grid(True)
    ax.legend()
    st.pyplot(fig, clear_figure=True)
    plt.close(fig)

    stream = io.StringIO()
    doc.write(stream)
    st.download_button(
        "Descargar Plano CAD (.dxf)",
        data=stream.getvalue().encode("utf-8"),
        file_name="zapata_automatica.dxf",
        mime="application/dxf",
        key="m11_dl"
    )
    mostrar_motor(
        que_hace="Exporta geometría vectorial a DXF.",
        procedimiento=f"Traza zapata de {B}x{L_zap} m.",
        codigo='doc = ezdxf.new("R2010")'
    )

# region MODULO_12_SHAPELY
elif modulo == MODULOS[11]:
    st.header("12. `shapely`: Retiro Municipal y Área Útil")
    retiro = st.slider("Retiro municipal (m):", 0.0, 5.0, 2.0, 0.5, key="m12_ret")
    df_lote = pd.DataFrame({
        "X (m)": [0.0, 20.0, 22.0, 2.0],
        "Y (m)": [0.0, 0.0, 15.0, 14.0]
    })
    df_lote_edit = st.data_editor(df_lote, num_rows="dynamic", width="stretch", key="m12_editor").dropna()

    if len(df_lote_edit) >= 3:
        coords = list(zip(df_lote_edit["X (m)"], df_lote_edit["Y (m)"]))
        lote = Polygon(coords)
        if lote.is_valid:
            area_util = lote.buffer(-retiro)
            c1, c2 = st.columns(2)
            c1.metric("Área Total", f"{lote.area:.2f} m²")
            c2.metric("Área Útil", f"{area_util.area:.2f} m²")

            fig, ax = plt.subplots(figsize=(6, 3.5))
            x_l, y_l = lote.exterior.xy
            ax.plot(x_l, y_l, color="black", linewidth=2, label="Lindero")
            if not area_util.is_empty and area_util.geom_type == "Polygon":
                x_u, y_u = area_util.exterior.xy
                ax.fill(x_u, y_u, alpha=0.35, color=COLOR_UCACUE, label="Construible")
            ax.set_aspect("equal")
            ax.grid(True)
            ax.legend()
            st.pyplot(fig, clear_figure=True)
            plt.close(fig)
            mostrar_motor(
                que_hace="Aplica buffer negativo a polígonos.",
                procedimiento=f"Calcula retiro de {retiro} m.",
                codigo="area_util = lote.buffer(-retiro)"
            )
        else:
            st.error("El polígono se auto-intersecta.")

# region MODULO_13_ANASTRUCT
elif modulo == MODULOS[12]:
    st.header("13. `anastruct`: Pórtico 2D Paramétrico")
    c1, c2, c3, c4, c5 = st.columns(5)
    L_p = c1.slider("Luz L (m):", 2.0, 10.0, 5.0, 0.5, key="m13_l")
    H_p = c2.slider("Altura H (m):", 2.0, 6.0, 3.0, 0.5, key="m13_h")
    carga_w = c3.slider("Carga w (kN/m):", 5.0, 50.0, 15.0, 5.0, key="m13_w")
    apoyo = c4.selectbox("Apoyo:", ["Empotrado", "Articulado"], key="m13_ap")
    diagrama = c5.selectbox("Diagrama:", ["Momento Flector", "Fuerza Cortante", "Fuerza Axial", "Deformada"], key="m13_dg")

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

    st.pyplot(fig, clear_figure=True)
    plt.close(fig)
    mostrar_motor(
        que_hace="Resuelve pórticos 2D por elementos finitos.",
        procedimiento=f"Pórtico {L_p}x{H_p} m con apoyo {apoyo}.",
        codigo="ss.solve()"
    )

# region MODULO_14_SCIKIT_LEARN
elif modulo == MODULOS[13]:
    st.header("14. `scikit-learn`: Predicción de f'c")
    df_lab = pd.DataFrame({
        "Relacion a/c": [0.40, 0.45, 0.50, 0.55, 0.60, 0.65],
        "f'c (MPa)": [38.0, 33.5, 29.0, 25.0, 21.5, 18.0]
    })
    df_lab_edit = st.data_editor(df_lab, num_rows="dynamic", width="stretch", key="m14_editor").dropna()

    if len(df_lab_edit) >= 2:
        X_ac = df_lab_edit[["Relacion a/c"]].to_numpy(dtype=float)
        y_fc = df_lab_edit["f'c (MPa)"].to_numpy(dtype=float)
        modelo = LinearRegression().fit(X_ac, y_fc)
        ac_nuevo = st.slider("Relación a/c:", 0.30, 0.75, 0.48, 0.01, key="m14_ac")
        fc_predicho = modelo.predict([[ac_nuevo]])[0]
        r2 = modelo.score(X_ac, y_fc)

        c1, c2 = st.columns(2)
        c1.metric("f'c predicho", f"{fc_predicho:.2f} MPa")
        c2.metric("R²", f"{r2:.4f}")

        fig, ax = plt.subplots(figsize=(6, 3.5))
        ax.scatter(X_ac, y_fc, color=COLOR_UCACUE, label="Ensayos")
        x_linea = np.linspace(X_ac.min(), X_ac.max(), 50).reshape(-1, 1)
        ax.plot(x_linea, modelo.predict(x_linea), color=ACENTO_UCACUE, label="Recta")
        ax.scatter([ac_nuevo], [fc_predicho], color="green", s=120, zorder=5, label="Predicción")
        ax.set_xlabel("Relación a/c")
        ax.set_ylabel("f'c (MPa)")
        ax.grid(True)
        ax.legend()
        st.pyplot(fig, clear_figure=True)
        plt.close(fig)
        mostrar_motor(
            que_hace="Ajusta una regresión lineal sobre ensayos.",
            procedimiento=f"Predice f'c para a/c={ac_nuevo}.",
            codigo="modelo = LinearRegression().fit(X_ac, y_fc)"
        )

# region MODULO_15_STREAMLIT
elif modulo == MODULOS[14]:
    st.header("15. `streamlit`: Controles de Interfaz")
    c1, c2 = st.columns(2)
    proyecto_st = c1.text_input("Obra:", "Puente Vehicular Cuenca", key="m15_obra")
    tipo_suelo = c2.radio("Suelo:", ["Roca", "Suelo Firme", "Arcilla Blanda"], horizontal=True, key="m15_suelo")
    c3, c4 = st.columns(2)
    incluir_sismo = c3.checkbox("Carga sísmica", value=True, key="m15_sismo")
    fs = c4.select_slider("Factor de seguridad:", options=[1.2, 1.4, 1.6, 2.0], value=1.6, key="m15_fs")

    if tipo_suelo == "Arcilla Blanda" and incluir_sismo:
        st.warning(f"{proyecto_st}: suelo crítico con sismo (FS={fs}).")
    else:
        st.success(f"{proyecto_st}: {tipo_suelo} (FS={fs}).")
    mostrar_motor(
        que_hace="Sincroniza controles interactivos en tiempo real.",
        procedimiento="Evalúa condiciones de suelo y sismo.",
        codigo="st.radio('Suelo:', ['Roca', 'Suelo Firme', 'Arcilla Blanda'])"
    )
# endregion