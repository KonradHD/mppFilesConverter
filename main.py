from datetime import *
import os
import jpype 




def fun():
    print("dsadadasdx")

    # Instantiate a Project object
    print(tsk.__version__)
    prj = tsk.Project()
    # Add task to the project
    task1 = prj.root_task.children.add("Task 1")
    # Setup task attributes
    task1.start = datetime(2023, 1, 15)
    task1.duration = prj.get_duration(1.0, tsk.TimeUnitType.DAY)
    # Add another task
    task2 = prj.root_task.children.add("Task 2")
    task2.start = datetime(2023, 1, 16)
    task2.duration = prj.get_duration(2.0, tsk.TimeUnitType.DAY)
    # Save created project
    prj.save("HelloProject.mpp")

def fun2():
    print("jpype")
    jpype.startJVM()
    #jpype.startJVM()
    java_str = jpype.JString("Hello from Java!")
    print(java_str)
    java_home = os.environ.get("JAVA_HOME")
    print(java_home)
    jpype.shutdownJVM()


def main():
    base_dir = os.getcwd()

    mpxj_dir = os.path.join(base_dir, "mpxj")
    
    # Lista do przechowywania ścieżek do wszystkich plików JAR
    classpath_list = []
    
    # Dodaj główny plik JAR MPXJ
    main_jar_path = os.path.join(mpxj_dir, "mpxj.jar")
    classpath_list.append(main_jar_path)
    
    # Dodaj wszystkie pliki JAR z folderu lib/
    lib_dir = os.path.join(mpxj_dir, "lib")
    if os.path.isdir(lib_dir):
        for filename in os.listdir(lib_dir):
            if filename.endswith(".jar"):
                classpath_list.append(os.path.join(lib_dir, filename))


    # Start JVM z poprawnym classpath
    if not jpype.isJVMStarted():
        jpype.startJVM(classpath=classpath_list)

    UniversalProjectReader = jpype.JClass("org.mpxj.reader.UniversalProjectReader")
    ProjectFile = jpype.JClass("org.mpxj.ProjectFile")
    #from net.sf.mpxj.reader import UniversalProjectReader

    # Ścieżka do pliku MPP
    file_path = "file.mpp"

    # Tworzymy czytnik
    reader = UniversalProjectReader()
    project = reader.read(file_path)
    if(project is None):
        print("Błąd odczytu pliku MPP")
        # Zamknięcie JVM
        jpype.shutdownJVM()
        return
    # Wyświetlamy informacje o zadaniach
    tasks = project.getTasks()
    for task in tasks:
        if task is not None:
            print(f"Task ID: {task.getID()}, Name: {task.getName()}, Start: {task.getStart()}, Finish: {task.getFinish()}")

    # Zamknięcie JVM
    jpype.shutdownJVM()

if __name__ == "__main__": 
    main()