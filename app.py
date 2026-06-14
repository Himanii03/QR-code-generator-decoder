# virtual environment: install dependencies
#virtual space- ( python 3.9  pyqrcode)

# external dependencies 
# python 3.9 -packages which are compatible with this version
# but not compatible other higher version
#conda -
#venv 
#python -m venv qr_env
#activating 
# qr_env\Scripts\activate
# source qr_env\Scripts\activate (mac/linux)
#requirements.txt
# pip install -r requirements.txt
# link 
# encode link into qr
# decoding a qr - convert qr code back to link 
# pyqrcode- generates qr code  1.0,  3.2 ,3.13 
# 10.0 # python 3.2 
# pypng library 
# base environment 
import pyqrcode
import png 
link="https://www.linkedin.com/in/himani-s-841397260?fromQR=1"
qr_code=pyqrcode.create(link)  #this creates qr code obj
qr_code.png("linkedin.png",scale=5) # this saves your image
