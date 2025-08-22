import datetime
journal_notebook=open(r"C:\Users\hp\Desktop\Daily Journal\journals\journal1.txt",'a+')

def Write_Journal():
    print("Start your journaling here(Write 'END' in new line to stop writing):")
    with open(r"C:\Users\hp\Desktop\Daily Journal\journals\journal1.txt",'a+') as Journal_notebook:
        journal_notebook.seek(0,2) 
        lines=[]
        while True:
            line=input()
            if line.strip().upper()=="END":
                break
            lines.append(line)
        
        story = '\n'.join(lines)
        journal_notebook.write('\n'+ story +'\n')

def View_Journal():
    with open(r"C:\Users\hp\Desktop\Daily Journal\journals\journal1.txt",'a+') as Journal_notebook:
        journal_notebook.seek(0)
        print('-'*50)
        viewing=journal_notebook.read()
        print(viewing)

Write_Journal()
View_Journal()