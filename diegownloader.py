import yt_dlp

print(""" ____  _                                _                 _           
|  _ \(_) ___  __ _  _____      ___ __ | | ___   __ _  __| | ___ _ __ 
| | | | |/ _ \/ _` |/ _ \ \ /\ / / '_ \| |/ _ \ / _` |/ _` |/ _ \ '__|
| |_| | |  __/ (_| | (_) \ V  V /| | | | | (_) | (_| | (_| |  __/ |   
|____/|_|\___|\__, |\___/ \_/\_/ |_| |_|_|\___/ \__,_|\__,_|\___|_|   
              |___/                                                   """)

#---------FUNCIONES DE DESCARGA--------------------------------------
def DownAud():
        url=input('Ingrese url a descargar audio --> ')
        yt_ops={
            'format':'bestaudio',
            'noplaylist':True,
            'postprocessors':[{
                'key':'FFmpegExtractAudio',
                'preferredcodec':'m4a',
        }]  
            }
        with yt_dlp.YoutubeDL(yt_ops) as ydl:
            error_code=ydl.download(url)

def DownVid():
        url=input('Ingrese url a descargar Video --> ')
        yt_ops_V={
           'format':'bestvideo+bestaudio/best',
            'merge_output_format':'mp4',
            'noplaylist':True,
            }
        with yt_dlp.YoutubeDL(yt_ops_V) as ydl:
            error_code=ydl.download(url)
#--------------------------------------------------------
while True:
    try:
        option_extract=int(input('Desea descargar en formato de Audio(1) / Video(2) / Salir(3) : '))
        if option_extract==1:
          DownAud()
        elif option_extract==2:
             DownVid()
        elif option_extract==3:
             print('¡Hasta luego!')
             break
        else:
             print('porfavor selecciona entre 1 o 2 o 3')
    except:
         print('Porfavor selecciona solo entre las opciones validas')
            


