import webbrowser

def neps_url():
    url = "https://solucionjb.nuevaeps.com.co/portalcuentasmedicasweb/facturas"
    webbrowser.open(url)

def aic_url():
    url = "https://salud.aicsalud.org.co/Externo/BoxaludExterno/Seguridad/Login.aspx"
    webbrowser.open(url)

def fomag_url():
    url = "https://medicamentos.dygconsultores.com.co/medicamentos_facturas/ingreso.php"
    webbrowser.open(url)

# import subprocess

# def neps_url():
#     url = "https://solucionjb.nuevaeps.com.co/portalcuentasmedicasweb/facturas"
#     chrome_path = "C:/Program Files/Google/Chrome/Application/chrome.exe"
#     subprocess.Popen([chrome_path, "--start-fullscreen", url])
    