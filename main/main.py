import os
from datetime import date

Journal_notebook_dir = r'C:\Users\hp\Desktop\Daily Journal\journals'
os.makedirs(Journal_notebook_dir,exist_ok=True)

class JOURNAL():

    def get_page_filename():
        today = str(date.today())

        # Check if the file already exists
        for fname in os.listdir(Journal_notebook_dir):
            if today in fname:
                return os.path.join(Journal_notebook_dir,fname)
        
        # if page dosen't exists already
        existing_pages=[
            int(f.split("_")[0].replace("page",""))
            for f in os.listdir(Journal_notebook_dir) if f.startswith("page")
        ]
        next_page=max(existing_pages,default=0)+1
        return os.path.join(Journal_notebook_dir,f"page{next_page}_{today}.txt")
    
    def Add_entry():
        print("Start your journaling here , type 'end' in new line to stop writing!!")

        lines=[]
        while True:
            line=input()
            if line.strip().upper()=="END":
                break
            lines.append(line)
        
        story = "\n".join(lines)

        filename = JOURNAL.get_page_filename()
        with open(filename,'a+',encoding='utf-8') as f:
            if len(story)>=1:
                f.write('\n'+story+'\n')
                print("Entry added successfully!!!")
        
    def View_journal():
        def View_all():
            files = [f for f in os.listdir(Journal_notebook_dir) if f.startswith("page")]
            files = sorted(files, key=lambda x: int(x.split("_")[0].replace("page", "")))  # sort by page number

            if not files:
                print("No entries found!!")
            for f in files:
                print(f"{'='*7} {f} {'='*7}")
                with open(os.path.join(Journal_notebook_dir,f),'r') as ff:
                    print(ff.read())

        def View_by_page():
            page_no=input("Enter page no:").strip()
            Target_file = None

            for file in os.listdir(Journal_notebook_dir):
                if file.startswith(f"page{page_no}_"):
                    Target_file=file
            
            if Target_file:
                print(f"{'='*7} {Target_file} {'='*7}")
                with open(os.path.join(Journal_notebook_dir,Target_file),'r') as f:
                    print(f.read())
            else:
                print("File doesn't exists")
        
        def View_by_date():
            DATE = input("Enter date in 'YYYY-MM-DD' format").strip()
            Target_file=None
            
            for file in os.listdir(Journal_notebook_dir):
                if file.endswith(f"{DATE}.txt"):
                    Target_file=file
            
            if Target_file:
                print(f"{'='*7} {Target_file} {'='*7}")
                with open(os.path.join(Journal_notebook_dir,Target_file),'r') as f:
                    print(f.read())
            
            else:
                print("Entry not found")

        print("""1.View all entries
2.View entry by page number
3.View entry by date
""")
        choice=input("Enter your choice:")
        if choice=='1':
            View_all()

        elif choice=='2':
            View_by_page()
        
        elif choice=='3':
            View_by_date()
        
        else:
            print("invalid option")
        
while True:
    print("""1.ADD JOURNAL ENTRY
2.VIEW JOURNAL 
3.EXIT
    """)

    choice=input("CHOOSE FROM THE ABOVE OPTIONS:")

    if choice=='1':
        JOURNAL.Add_entry()
    elif choice=='2':
        JOURNAL.View_journal()
    elif choice=='3':
        print('Exiting....')
        break
    else:
        print("Invalid option")

