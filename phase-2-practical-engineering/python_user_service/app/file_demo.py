def read_notes():
    with open("data/notes.txt", "r", encoding="utf-8") as file:
        content = file.read()
        print(len(content))
        print(len(content.splitlines()))
    
    print(content)


def write_report():
    report = "AI Learning Assistant Report\nStatus: Running"
    
    # with open("data/report.txt", "w", encoding="utf-8") as file:
    #     file.write(report)
    with open("data/report.txt", "a", encoding="utf-8") as file:
        file.write("\nNew report generated.")
        
def append_note():
    
    with open("data/notes.txt", "a", encoding="utf-8") as file:
        file.write("\nPython file handling is useful")

if __name__ == "__main__":
    read_notes()
    write_report()
    append_note()
        
    
