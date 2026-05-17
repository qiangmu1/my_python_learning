import os,shutil
import time,pdfplumber
path1=r"C:\Users\29787\Desktop\作业"
path2=r"C:\Users\29787\Desktop\作业1"
for cpp_file in os.listdir(path1):
    if cpp_file.endswith('cpp'):
        tempt=cpp_file.replace('.cpp','')
        tempt=tempt.replace('p','')
        tempt=os.path.join(path1,tempt)
        tempt+='.pdf'
        if os.path.exists(tempt):
            pdfname

