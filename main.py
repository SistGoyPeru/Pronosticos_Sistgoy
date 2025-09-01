from scraper import FootballDataScraper
from clases import liga
import matplotlib.pyplot as plt
import streamlit as st
import polars as pl
from datetime import datetime,date



def main():
  
    urls={
          "Liga Peruana":"https://www.livefutbol.com/todos_partidos/per-primera-division-2025-clausura/", 
          "Liga Argentina":"https://www.livefutbol.com/todos_partidos/arg-primera-division-2025-clausura/",
          "Liga Bolivia":"https://www.livefutbol.com/todos_partidos/bol-division-profesional-2025/",
          "Liga Colombia":"https://www.livefutbol.com/todos_partidos/col-primera-a-2025-clausura/",
          "Liga Ecuador":"https://www.livefutbol.com/todos_partidos/ecu-serie-a-2025/",
          "Liga Chile":"https://www.livefutbol.com/todos_partidos/chi-primera-division-2025/",
          "Liga Uruguay":"https://www.livefutbol.com/todos_partidos/uru-primera-division-2025-clausura/",
          "Liga Venezuela":"https://www.livefutbol.com/todos_partidos/ven-primera-division-2025-clausura/",
          "Liga Paraguay":"https://www.livefutbol.com/todos_partidos/par-primera-division-2025-clausura/",
          "Liga Brasil":"https://www.livefutbol.com/todos_partidos/bra-serie-a-2025/" ,
          "Liga Española":"https://www.livefutbol.com/todos_partidos/esp-primera-division-2025-2026/" ,
          "Liga Española Femenina":"https://www.livefutbol.com/todos_partidos/esp-frauen-primera-division-2025-2026/" ,
          "Liga Española 2":"https://www.livefutbol.com/todos_partidos/esp-segunda-division-2025-2026/" ,
          "Liga Francesa":"https://www.livefutbol.com/todos_partidos/fra-ligue-1-2025-2026/" ,
          "Liga Alemana":"https://www.livefutbol.com/todos_partidos/bundesliga-2025-2026/" ,
          "Liga Italiana":"https://www.livefutbol.com/todos_partidos/ita-serie-a-2025-2026/" ,
          "Liga Inglesa":"https://www.livefutbol.com/todos_partidos/eng-premier-league-2025-2026/",
          "Liga Honduras":"https://www.livefutbol.com/todos_partidos/hon-liga-nacional-2025-2026-apertura/",
        
          }

    ligas = pl.Series(list(urls.keys())).unique().sort().to_list()

    st.sidebar.title("**Ligas Disponibles**")
    LigasDisponibles=st.sidebar.selectbox("Liga Para Pronosticar",ligas)
    url = urls[LigasDisponibles]
    Ligas=liga(url)
    
    st.markdown("## "+LigasDisponibles)
    
    a, b = st.columns(2)
    a.metric("Promedio de Goles a Favor",format(Ligas.promedioGFL(),'.2f'),format(Ligas.promedioGFL()-1,'.2f'),border=True)
             
    b.metric("Promedio de Goles Encontra",format(Ligas.promedioGCL(),'.2f'),format(Ligas.promedioGCL()-1,'.2f'),border=True)
    
    
    result_checkbox=st.sidebar.checkbox("Mostrar Calendario de Partidos")
    if result_checkbox:
      
      filtro=st.sidebar.radio("Selecciona el Filtro",["Fechas","Todos"])
      if filtro=="Todos":
        st.write(Ligas.data())
      else:
        fecha=st.sidebar.date_input("Selecciona la Fecha para Pronosticar",date.today())
        Filtrofechas=Ligas.data().filter(pl.col("Fecha")==datetime.strftime(fecha,'%d.%m.%Y'))
        st.write(Filtrofechas)
        filtro=Filtrofechas["Local","Visita"]
        nuevo_filtro=filtro.with_columns(pl.col("Local")+" vs "+pl.col("Visita").alias("Encuentro")) 
        encuentros=st.sidebar.radio("Selecciona el Tipo de Encuentro",[nuevo_filtro["Local"].to_list()[i] for i in range(nuevo_filtro.height)])
        for i in range(nuevo_filtro.height):
          if encuentros==nuevo_filtro["Local"].to_list()[i]:
            local=filtro["Local"].to_list()[i]
            visita=filtro["Visita"].to_list()[i]
            st.write("**"+local+" vs "+visita+"**")
            total1,total2=st.columns(2,gap='large')
            with total1:
               st.markdown("**Fuerza Ofensiva Local:** "+format(Ligas.promEFL(local),'.2f'))
               st.markdown("**Fuerza Defensiva Local:** "+format(Ligas.fuerzaDefensivaLocal(local),'.2f'))
               st.markdown("**Fuerza promedio Local:** "+format(Ligas.fuerzaPromedioLocal(local,visita),'.2f'))
            with total2:
               st.markdown("**Fuerza Ofensiva Visita:** "+format(Ligas.promEFV(visita),'.2f'))
               st.markdown("**Fuerza Defensiva Visita:** "+format(Ligas.fuerzaDefensivaVisita(visita),'.2f'))
               st.markdown("**Fuerza promedio Visita:** "+format(Ligas.fuerzaPromedioVisita(local,visita),'.2f')) 
            st.markdown("**Probabilidades de Resultado ( 1-X-2 ):**")
            c1,c2,c3=st.columns(3,gap='large')
            with c1:
              st.metric("Kpi Victoria Local",format(Ligas.VictoriaLocal(local,visita)*100,'.2f')+"%",format(1/Ligas.VictoriaLocal(local,visita),'.2f'),border=True)
            with c2:
              st.metric("Kpi Empate",format(Ligas.EmpateResultado(local,visita)*100,'.2f')+"%",format(1/Ligas.EmpateResultado(local,visita),'.2f'),border=True)
            with c3:
              st.metric("Kpi Victoria Visita",format(Ligas.VictoriaVisita(local,visita)*100,'.2f')+"%",format(1/Ligas.VictoriaVisita(local,visita),'.2f'),border=True)
              
            st.markdown("**Doble Opòrtunidad:**")
            c1,c2,c3=st.columns(3,gap='large')
            with c1:
              st.metric("Kpi 1X",format((Ligas.VictoriaLocal(local,visita)+Ligas.EmpateResultado(local,visita))*100,'.2f')+"%",format(1/(Ligas.VictoriaLocal(local,visita)+Ligas.EmpateResultado(local,visita)),'.2f'),border=True)
            with c2:
              st.metric("Kpi 12",format((Ligas.VictoriaVisita(local,visita)+Ligas.VictoriaLocal(local,visita))*100,'.2f')+"%",format(1/(Ligas.VictoriaVisita(local,visita)+Ligas.VictoriaLocal(local,visita)),'.2f') ,border=True)
            with c3:
              st.metric("Kpi 2X",format((Ligas.EmpateResultado(local,visita)+Ligas.VictoriaVisita(local,visita))*100,'.2f')+"%",format(1/(Ligas.EmpateResultado(local,visita)+Ligas.VictoriaVisita(local,visita)),'.2f'),border=True)
            
            st.markdown("**Probabilidades de Mas/Menos Goles:**")
            
            c1,c2=st.columns(2,gap='large')
            with c1:
              st.metric("Kpi Mas de 0.5 Goles",format(Ligas.masde05goles(local,visita)*100,'.2f')+"%",format(1/Ligas.masde05goles(local,visita),'.2f'),border=True)
              st.metric("Kpi Mas de 1.5 Goles",format(Ligas.masde15goles(local,visita)*100,'.2f')+"%",format(1/Ligas.masde15goles(local,visita),'.2f'),border=True)
              st.metric("Kpi Mas de 2.5 Goles",format(Ligas.masde25goles(local,visita)*100,'.2f')+"%",format(1/Ligas.masde25goles(local,visita),'.2f'),border=True)
              st.metric("Kpi Mas de 3.5 Goles",format(Ligas.masde35goles(local,visita)*100,'.2f')+"%",format(1/Ligas.masde35goles(local,visita),'.2f'),border=True)
              st.metric("Kpi mas de 4.5 Goles",format(Ligas.masde45goles(local,visita)*100,'.2f')+"%",format(1/Ligas.masde45goles(local,visita),'.2f'),border=True)
              st.metric("Kpi mas de 5.5 Goles",format(Ligas.masde55goles(local,visita)*100,'.2f')+"%",format(1/Ligas.masde55goles(local,visita),'.2f'),border=True)
              
              st.metric("Kpi Sin Goles",format(Ligas.cerogoles(local,visita)*100,'.2f')+"%",format(1/Ligas.cerogoles(local,visita),'.2f'),border=True)
              st.metric("Kpi uno Marca Goles",format(Ligas.solounomarca(local,visita)*100,'.2f')+"%",format(1/Ligas.solounomarca(local,visita),'.2f'), border=True)
              
              
            with c2:
              st.metric("Kpi Menos de 0.5 Goles",format(Ligas.menosde05goles(local,visita)*100,'.2f')+"%",format(1/Ligas.menosde05goles(local,visita),'.2f'),border=True)
              st.metric("Kpi Menos de 1.5 Goles",format(Ligas.menosde15goles(local,visita)*100,'.2f')+"%",format(1/Ligas.menosde15goles(local,visita),'.2f'),border=True)
              st.metric("Kpi Menos de 2.5 Goles",format(Ligas.menosde25goles(local,visita)*100,'.2f')+"%",format(1/Ligas.menosde25goles(local,visita),'.2f'),border=True)
              st.metric("Kpi Menos de 3.5 Goles",format(Ligas.menosde35goles(local,visita)*100,'.2f')+"%",format(1/Ligas.menosde35goles(local,visita),'.2f'),border=True)
              st.metric("Kpi Menos de 4.5 Goles",format(Ligas.menosde45goles(local,visita)*100,'.2f')+"%",format(1/Ligas.menosde45goles(local,visita),'.2f'),border=True)
              st.metric("Kpi Menos de 5.5 Goles",format(Ligas.menosde55goles(local,visita)*100,'.2f')+"%",format(1/Ligas.menosde55goles(local,visita),'.2f'),border=True)
              
              st.metric("Kpi Con Goles",format(Ligas.congoles(local,visita)*100,'.2f')+"%",format(1/Ligas.congoles(local,visita),'.2f'),border=True) 
              st.metric("Kpi Ambos Equipos Marcan",format(Ligas.ambosmarcan(local,visita)*100,'.2f')+"%",format(1/Ligas.ambosmarcan(local,visita),'.2f'),border=True)
              
             
              
            
          
          
            
              
            
               
                
               
              
        
        
        
              
            
          
          
        
        
        
        
          
          
          
        
        
        

    
    

if __name__ == "__main__":
  main()
