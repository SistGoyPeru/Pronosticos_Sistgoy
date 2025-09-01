from scraper import FootballDataScraper
import polars as pl
from scipy.stats import poisson






class liga():
    def __init__(self, url):
        self.url = url
        self.scraper = FootballDataScraper(url)

    def data(self):
        return self.scraper.scrape_data()
    
    def equipos_local(self):
        df = self.data()
        return df['Local'].unique().sort()       
        
    def equipos_visita(self):
        df = self.data()
        return df['Visita'].unique().sort()
        
    def promedioGFL(self):
        df = self.data()
        return df['GA'].mean()
         
    def promedioGCL(self):
        df = self.data()
        return df['GC'].mean()
        
    def promedioGFV(self):
        df = self.data()
        return df['GC'].mean()
        
    def promedioGCV(self):
        df = self.data()
        return df['GA'].mean()

        
    def promEFL(self,local):
        df = self.data()
        df = df.filter(pl.col("Local") == local)
        return df['GA'].mean()

        
    def promECL(self,local):
        df = self.data()
        df = df.filter(pl.col("Local") == local)
        return df['GC'].mean()

        
    def promEFV(self,visita):
        df = self.data()
        df = df.filter(pl.col("Visita") == visita)
        return df['GC'].mean()

    
    def promECV(self,visita):
        df = self.data()    
        df = df.filter(pl.col("Visita") == visita)
        return df['GA'].mean()

        
    def fuerzaOfensivaLocal(self, local):       
        return self.promEFL(local) / self.promedioGFL()
    
    def fuerzaDefensivaLocal(self, local):
        return self.promECL(local) / self.promedioGCL()
    
    def fuerzaOfensivaVisita(self, visita):
        return self.promEFV(visita) / self.promedioGFV()
    
    def fuerzaDefensivaVisita(self, visita):
        return self.promECV(visita) / self.promedioGCV()
        
    def fuerzaPromedioLocal(self, local, visita):
        return (self.promEFL(local) * self.fuerzaDefensivaVisita(visita)) 
    
    def fuerzaPromedioVisita(self, local, visita):
        return (self.promEFV(visita) * self.fuerzaDefensivaLocal(local)) 
    
    def EmpateResultado(self, local, visita):
        empate = 0.0
    
        fuerza_promedio_local = self.fuerzaPromedioLocal(local, visita)
        fuerza_promedio_visita = self.fuerzaPromedioVisita(local, visita)
    
        umbral = 1e-10
    
        for x in range(11):
        
            prob_local = poisson.pmf(x, fuerza_promedio_local)
            prob_visita = poisson.pmf(x, fuerza_promedio_visita)
            
           
            prob_empate_actual = prob_local * prob_visita
            empate += prob_empate_actual
         
            if prob_local < umbral or prob_visita < umbral:
                break
            
        return empate
            
                
            
    def VictoriaLocal(self, local, visita):
        victoria = 0.0
        fuerza_local = self.fuerzaPromedioLocal(local, visita)
        fuerza_visita = self.fuerzaPromedioVisita(local, visita)
        
        # Buclea solo los goles del equipo visitante (hasta un límite razonable)
        for y in range(21):
            prob_visita_y = poisson.pmf(y, fuerza_visita)
            
            # Probabilidad de que el local marque más de y goles
            prob_local_mas_y = 1 - poisson.cdf(y, fuerza_local)
            
            victoria += prob_visita_y * prob_local_mas_y
            
        return victoria
    
    def VictoriaVisita(self, local, visita):
        victoria = 0.0
        fuerza_local = self.fuerzaPromedioLocal(local, visita)
        fuerza_visita = self.fuerzaPromedioVisita(local, visita)
        
        # Buclea solo los goles del equipo local (hasta un límite razonable)
        for x in range(21):
            prob_local_x = poisson.pmf(x, fuerza_local)
            
            # Probabilidad de que el visitante marque más de x goles
            prob_visita_mas_x = 1 - poisson.cdf(x, fuerza_visita)
            
            victoria += prob_local_x * prob_visita_mas_x
            
        return victoria
    
    def masde05goles(self, local, visita):
        masde05 = 0.0
        fuerza_local = self.fuerzaPromedioLocal(local, visita)
        fuerza_visita = self.fuerzaPromedioVisita(local, visita)
        
        # Buclea solo los goles del equipo local (hasta un límite razonable)
        for x in range(21):
            prob_local_x = poisson.pmf(x, fuerza_local)
            
            # Buclea solo los goles del equipo visitante (hasta un límite razonable)
            for y in range(21):
                prob_visita_y = poisson.pmf(y, fuerza_visita)
                
                if (x + y) > 0:
                    masde05 += prob_local_x * prob_visita_y
                    
        return masde05
    
    def masde15goles(self, local, visita):
        masde15 = 0.0
        fuerza_local = self.fuerzaPromedioLocal(local, visita)
        fuerza_visita = self.fuerzaPromedioVisita(local, visita)
        
        # Buclea solo los goles del equipo local (hasta un límite razonable)
        for x in range(21):
            prob_local_x = poisson.pmf(x, fuerza_local)
            
            # Buclea solo los goles del equipo visitante (hasta un límite razonable)
            for y in range(21):
                prob_visita_y = poisson.pmf(y, fuerza_visita)
                
                if (x + y) > 1:
                    masde15 += prob_local_x * prob_visita_y
                    
        return masde15
    
    def masde25goles(self, local, visita):
        masde25 = 0.0
        fuerza_local = self.fuerzaPromedioLocal(local, visita)
        fuerza_visita = self.fuerzaPromedioVisita(local, visita)
        
        # Buclea solo los goles del equipo local (hasta un límite razonable)
        for x in range(21):
            prob_local_x = poisson.pmf(x, fuerza_local)
            
            # Buclea solo los goles del equipo visitante (hasta un límite razonable)
            for y in range(21):
                prob_visita_y = poisson.pmf(y, fuerza_visita)
                
                if (x + y) > 2:
                    masde25 += prob_local_x * prob_visita_y
                    
        return masde25
    
    def masde35goles(self, local, visita):
        masde35 = 0.0
        fuerza_local = self.fuerzaPromedioLocal(local, visita)
        fuerza_visita = self.fuerzaPromedioVisita(local, visita)
        
        # Buclea solo los goles del equipo local (hasta un límite razonable)
        for x in range(21):
            prob_local_x = poisson.pmf(x, fuerza_local)
            
            # Buclea solo los goles del equipo visitante (hasta un límite razonable)
            for y in range(21):
                prob_visita_y = poisson.pmf(y, fuerza_visita)
                
                if (x + y) > 3:
                    masde35 += prob_local_x * prob_visita_y
                    
        return masde35
    
    def masde45goles(self, local, visita):
        masde45 = 0.0
        fuerza_local = self.fuerzaPromedioLocal(local, visita)
        fuerza_visita = self.fuerzaPromedioVisita(local, visita)
        
        # Buclea solo los goles del equipo local (hasta un límite razonable)
        for x in range(21):
            prob_local_x = poisson.pmf(x, fuerza_local)
            
            # Buclea solo los goles del equipo visitante (hasta un límite razonable)
            for y in range(21):
                prob_visita_y = poisson.pmf(y, fuerza_visita)
                
                if (x + y) > 4:
                    masde45 += prob_local_x * prob_visita_y
                    
        return masde45
    
    def masde55goles(self, local, visita):
        masde55 = 0.0
        fuerza_local = self.fuerzaPromedioLocal(local, visita)
        fuerza_visita = self.fuerzaPromedioVisita(local, visita)
        
        # Buclea solo los goles del equipo local (hasta un límite razonable)
        for x in range(21):
            prob_local_x = poisson.pmf(x, fuerza_local)
            
            # Buclea solo los goles del equipo visitante (hasta un límite razonable)
            for y in range(21):
                prob_visita_y = poisson.pmf(y, fuerza_visita)
                
                if (x + y) > 5:
                    masde55 += prob_local_x * prob_visita_y
                    
        return masde55
    
    def menosde05goles(self, local, visita):
        menosde05 = 0.0
        fuerza_local = self.fuerzaPromedioLocal(local, visita)
        fuerza_visita = self.fuerzaPromedioVisita(local, visita)
        
        # Buclea solo los goles del equipo local (hasta un límite razonable)
        for x in range(21):
            prob_local_x = poisson.pmf(x, fuerza_local)
            
            # Buclea solo los goles del equipo visitante (hasta un límite razonable)
            for y in range(21):
                prob_visita_y = poisson.pmf(y, fuerza_visita)
                
                if (x + y) < 1:
                    menosde05 += prob_local_x * prob_visita_y
                    
        return menosde05
    
    def menosde15goles(self, local, visita):
        menosde15 = 0.0
        fuerza_local = self.fuerzaPromedioLocal(local, visita)
        fuerza_visita = self.fuerzaPromedioVisita(local, visita)
        
        # Buclea solo los goles del equipo local (hasta un límite razonable)
        for x in range(21):
            prob_local_x = poisson.pmf(x, fuerza_local)
            
            # Buclea solo los goles del equipo visitante (hasta un límite razonable)
            for y in range(21):
                prob_visita_y = poisson.pmf(y, fuerza_visita)
                
                if (x + y) < 2:
                    menosde15 += prob_local_x * prob_visita_y
                    
        return menosde15
    
    def menosde25goles(self, local, visita):
        menosde25 = 0.0
        fuerza_local = self.fuerzaPromedioLocal(local, visita)
        fuerza_visita = self.fuerzaPromedioVisita(local, visita)
        
        # Buclea solo los goles del equipo local (hasta un límite razonable)
        for x in range(21):
            prob_local_x = poisson.pmf(x, fuerza_local)
            
            # Buclea solo los goles del equipo visitante (hasta un límite razonable)
            for y in range(21):
                prob_visita_y = poisson.pmf(y, fuerza_visita)
                
                if (x + y) < 3:
                    menosde25 += prob_local_x * prob_visita_y
                    
        return menosde25
    
    def menosde35goles(self, local, visita):
        menosde35 = 0.0
        fuerza_local = self.fuerzaPromedioLocal(local, visita)
        fuerza_visita = self.fuerzaPromedioVisita(local, visita)
        
        # Buclea solo los goles del equipo local (hasta un límite razonable)
        for x in range(21):
            prob_local_x = poisson.pmf(x, fuerza_local)
            
            # Buclea solo los goles del equipo visitante (hasta un límite razonable)
            for y in range(21):
                prob_visita_y = poisson.pmf(y, fuerza_visita)
                
                if (x + y) < 4:
                    menosde35 += prob_local_x * prob_visita_y
                    
        return menosde35
    
    def menosde45goles(self, local, visita):
        menosde45 = 0.0
        fuerza_local = self.fuerzaPromedioLocal(local, visita)
        fuerza_visita = self.fuerzaPromedioVisita(local, visita)
        
        # Buclea solo los goles del equipo local (hasta un límite razonable)
        for x in range(21):
            prob_local_x = poisson.pmf(x, fuerza_local)
            
            # Buclea solo los goles del equipo visitante (hasta un límite razonable)
            for y in range(21):
                prob_visita_y = poisson.pmf(y, fuerza_visita)
                
                if (x + y) < 5:
                    menosde45 += prob_local_x * prob_visita_y
                    
        return menosde45
    
    def menosde55goles(self, local, visita):
        menosde55 = 0.0
        fuerza_local = self.fuerzaPromedioLocal(local, visita)
        fuerza_visita = self.fuerzaPromedioVisita(local, visita)
        
        # Buclea solo los goles del equipo local (hasta un límite razonable)
        for x in range(21):
            prob_local_x = poisson.pmf(x, fuerza_local)
            
            # Buclea solo los goles del equipo visitante (hasta un límite razonable)
            for y in range(21):
                prob_visita_y = poisson.pmf(y, fuerza_visita)
                
                if (x + y) < 6:
                    menosde55 += prob_local_x * prob_visita_y
                    
        return menosde55
    
    def cerogoles(self, local, visita):
        cerogoles = 0.0
        fuerza_local = self.fuerzaPromedioLocal(local, visita)
        fuerza_visita = self.fuerzaPromedioVisita(local, visita)
        
        prob_local_0 = poisson.pmf(0, fuerza_local)
        prob_visita_0 = poisson.pmf(0, fuerza_visita)
        
        cerogoles = prob_local_0 * prob_visita_0
        
        return cerogoles
    
    def congoles(self, local, visita):
        return 1 - self.cerogoles(local, visita)    
        

    def solounomarca(self, local, visita):
        unomarca = 0.0
        fuerza_local = self.fuerzaPromedioLocal(local, visita)
        fuerza_visita = self.fuerzaPromedioVisita(local, visita)
        
        prob_local_0 = poisson.pmf(0, fuerza_local)
        prob_visita_0 = poisson.pmf(0, fuerza_visita)
        
        prob_local_mas_0 = 1 - prob_local_0
        prob_visita_mas_0 = 1 - prob_visita_0
        
        unomarca = (prob_local_mas_0 * prob_visita_0) + (prob_local_0 * prob_visita_mas_0)
        
        return unomarca
    
    def ambosmarcan(self, local, visita):
        return 1 - self.solounomarca(local, visita) - self.cerogoles(local, visita) 
    
    
  


        