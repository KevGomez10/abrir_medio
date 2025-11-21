import os
import subprocess
import time

recursos_compartidos = [
    r"\\192.168.1.131\EncoderFiles",
    r"\\192.168.1.132\EncoderFiles",
    r"\\192.168.1.132\e",
    r"\\192.168.1.133",
    r"\\192.168.1.134",
    r"\\192.168.1.135",
    r"\\192.168.1.136\EncoderFiles",
    r"\\192.168.1.137\EncoderFiles"
]

def abrir_recurso(ruta):
    """Abre un recurso compartido en el Explorador de Windows"""
    try:
        
        subprocess.Popen(f'explorer "{ruta}"')
        print(f"✓ Abriendo: {ruta}")
        return True
    except Exception as e:
        print(f"✗ Error al abrir {ruta}: {e}")
        return False

def main():
    print("=" * 50)
    print("ABRIENDO RECURSOS COMPARTIDOS DE RED")
    print("=" * 50)
    print()
    
    exitosos = 0
    fallidos = 0
    
    for recurso in recursos_compartidos:
        if abrir_recurso(recurso):
            exitosos += 1
        else:
            fallidos += 1
        
        time.sleep(0.3)
    
    print()
    print("=" * 50)
    print(f"Proceso completado:")
    print(f"  Recursos abiertos exitosamente: {exitosos}")
    print(f"  Recursos con error: {fallidos}")
    print("=" * 50)

if __name__ == "__main__":
    main()