class TodoList:
    def __init__(self):
        self.task=[]
    
    def add_task(self,id,task_name,status):
        a={"id":id,"task":task_name, "status": status}
        self.task.append(a)
        print("task added successfully")

    def delete_task(self,task_id):
        for el in self.task:
            if el["id"]==task_id:
                self.task.remove(el)
                print("task deleted successfully")
        
    def view_tasks(self):
        print(self.task)


class TaskManager(TodoList):
    def __init__(self):
        super().__init__()
    
    def mark_completed(self,task_id):
        for el in self.task:
            if el["id"]==task_id:
                el["status"]="completed"
                print("task status updated")
            

    def filter_completed(self):
        for el in self.task:
            if el["status"]=="completed":
                print(el)

    def filter_pending(self):
        for el in self.task:
            if el["status"]=="pending":
                print(el)

    def clear_all(self):
        for el in self.task:
            if el["status"]=="completed":
                self.task.remove(el)


rehana=TaskManager()
rehana.add_task(1,"mini project","pending")
rehana.add_task(2,"project viva","pending")
rehana.add_task(3,"project","pending")
rehana.add_task(4,"speak up","pending")

rehana.delete_task(3)

rehana.view_tasks()

rehana.mark_completed(4)

rehana.view_tasks()

rehana.filter_completed()

rehana.filter_pending()

rehana.clear_all()

rehana.view_tasks()