import datetime
import os

journal_notebook_dir=r"C:\Users\hp\Desktop\Daily Journal\journals\journal1.txt"

def Write_Journal():
    print("Start your journaling here(Write 'END' in new line to stop writing):")

    lines=[]
    while True:
        line=input()
        if line.strip().upper()=="END":
            break
        lines.append(line)
        
    if len(lines)>=1:
        story = '\n'.join(lines)
        with open(journal_notebook_dir,'a') as f:
            f.write('\n'+ story +'\n')

def View_Journal():
    with open(journal_notebook_dir,'r') as f:
        print('-'*100)
        viewing=f.read()
        print(viewing)

Write_Journal()
View_Journal()