import streamlit as st
import pandas as pd

st.title("Calculadora Inteligente de Presupuesto Universitario")

st.write("""
Esta aplicacion te ayuda a calcular tu presupuesto mensual y saber 
si estas gastando mas de lo que deberias.
""")

with st.form("formulario_presupuesto"):

    st.subheader("Ingresa tus datos mensuales")

    ingreso = st.number_input("Ingreso mensual", min_value=0.0, step=10.0)

    comida = st.number_input("Gasto en comida", min_value=0.0, step=5.0)
    transporte = st.number_input("Gasto en transporte", min_value=0.0, step=5.0)
    materiales = st.number_input("Gasto en materiales de estudio", min_value=0.0, step=5.0)
    ocio = st.number_input("Gasto en ocio", min_value=0.0, step=5.0)
    otros = st.number_input("Otros gastos", min_value=0.0, step=5.0)

    enviado = st.form_submit_button("Calcular presupuesto")

if enviado:

    if ingreso == 0:
        st.error("El ingreso mensual no puede ser 0")
    else:

        total_gastos = comida + transporte + materiales + ocio + otros
        saldo = ingreso - total_gastos

        datos = {
            "Categoria": ["Comida", "Transporte", "Materiales", "Ocio", "Otros"],
            "Monto": [comida, transporte, materiales, ocio, otros]
        }

        df = pd.DataFrame(datos)

        st.subheader("Resumen de gastos")

        st.dataframe(df)

        st.write("Total de gastos:", total_gastos)
        st.write("Saldo restante:", saldo)

        st.subheader("Analisis del resultado")

        if saldo > 0:
            st.success("Vas bien. Estas gastando menos de lo que ingresas.")
        elif saldo == 0:
            st.warning("Estas gastando exactamente todo lo que ingresas.")
        else:
            st.error("Estas gastando mas de lo que ingresas. Debes reducir gastos.")