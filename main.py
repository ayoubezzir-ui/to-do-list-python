
def view_tasks(tasks):
    print("\n--- Liste des tâches ---")
    if not tasks:
         print("Aucune tâche à afficher.\n")
    else:
     for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")
    print()
def add_task(tasks):
     print("\n--- Liste des tâches ---")
     task = input("Entrez la tâche à ajouter: ")
     tasks.append(task)
     print(f"Tâche '{task}' ajoutée.\n")
     view_tasks(tasks) 
def delete_task(tasks):
    view_tasks(tasks) 
    if not tasks:
        return 0
    try:
        task_number = int(input("Entrez le numéro de la tâche à supprimer: "))
        if 1<= task_number <=len(tasks):
            remodeved_task =tasks.pop(task_number - 1)
            print(f"Tâche '{remodeved_task}' supprimée.")
        else:            print("Numéro de tâche invalide.")
    except ValueError:
        print("Veuillez entrer un numéro valide.")
def main():
  tasks = []
  while True: 
    print("choisire une option: ")
    print("1. Voir les tâches")
    print("2. Ajouter une tâche")
    print("3. Supprimer une tâche")
    print("4. Quitter")

    option = input("Entrez votre choix: ")
    if option == "1":
       view_tasks(tasks)
    elif option == "2":
       add_task(tasks)
    elif option == "3":
        delete_task(tasks)
    elif option == "4":
        print("Au revoir!")
        break

   


if __name__ == "__main__":
    main()