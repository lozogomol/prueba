import math

N = 100
total = 0.0

for i in range(1, N + 1):
    for j in range(2, N + 1):
        
        # Condición correcta del binomial
        if j <= i:
            
            numerador = math.comb(i, j)
            
            for k in range(3, N + 1):
                
                if k >= 4*i:
                    
                    discriminante = k**2 - 4*i*k
                    raiz = math.sqrt(discriminante)
                    
                    denominador = (-i + raiz) / 2
                    
                    if denominador != 0:
                        total += numerador / denominador

print("Resultado con N=100:", total)