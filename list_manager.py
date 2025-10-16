from linked_list import Node, LinkedList
# ============================================================================
# TASK CLASS SPECIFICATION
# ============================================================================
class Task:
    def __init__(self, name):
        self.name = name
        self.complete = "incomplete"
    
    def __str__(self):
        if self.complete == "complete":
            status = "Complete"
        else:
            status = "Incomplete"
        return f"{self.name} - {status}"
# ============================================================================
# TODOLIST CLASS SPECIFICATION
# ============================================================================
class ToDoList:
    def __init__(self, list_name="My Tasks"):
        self.list_name = list_name
        self.tasks = LinkedList()
#============================================================================
# 1. add_task:
#============================================================================    
    def add_task(self, task_name):
        new_task = Task(task_name)
        self.tasks.append(new_task)
        print(f"✓ Task added: '{task_name}'")
#============================================================================
# 2. complete_task:
#============================================================================    
    def complete_task(self, position):
        position = position - 1
        task = self.tasks.get_at_position(position)
        if task is None:
            print(f"Error: No task found at position {position}")
            return False
        
        task.complete = "complete"
        print(f"Task completed: '{task.name}'")
        return True
#============================================================================
# 3. remove_task:
#============================================================================
    def remove_task(self, position):
        position = position - 1
        task = self.tasks.get_at_position(position)
        if task is None:
            print(f"Error: No task found at position {position}")
            return False
        
        removed = self.tasks.delete_at_position(position)
        if removed:
            print(f"✓ Task removed: '{task.name}'")
            return True
        return False
#============================================================================
# 4, view_all_tasks:
#============================================================================
    def view_all_tasks(self):
        print(f"\n{self.list_name}")
        print("=" * len(self.list_name))
        if self.tasks.size == 0:
            print("No tasks yet!")
            return
        
        current = self.tasks.head
        position = 0
        while current:
            task = current.data
            print(f"{position}. {task}")
            current = current.next
            position += 1
    # ========================================================================
    # 5. view_incomplete_tasks:
    # ========================================================================
    def view_incomplete_tasks(self):
        print(f"\n{self.list_name} - Incomplete Tasks")
        print("=" * (len(self.list_name) + 19))
        if self.tasks.size == 0:
            print("No tasks yet!")
            return
        
        current = self.tasks.head
        position = 0
        incomplete_count = 0
        while current:
            task = current.data
            if task.complete == "incomplete":
                print(f"{position}. {task.name}")
                incomplete_count += 1

            current = current.next
            position += 1
        if incomplete_count == 0:
            print("All tasks are complete!")
#============================================================================
# 6. get_task_count:
#============================================================================
    def get_task_count(self):
        return self.tasks.size
#============================================================================
# 7. get_completion_stats:
#============================================================================
    def get_completion_stats(self):
        if self.tasks.size == 0:
            return 0.0
        
        complete_count = 0
        current = self.tasks.head
        while current:
            task = current.data
            if task.complete == "complete":
                complete_count += 1

            current = current.next
            
        percentage = (complete_count / self.tasks.size) * 100
        print(f"\nCompletion Statistics:")
        print(f"  Total tasks: {self.tasks.size}")
        print(f"  Complete: {complete_count}")
        print(f"  Incomplete: {self.tasks.size - complete_count}")
        print(f"  Completion rate: {percentage:.1f}%")
        return percentage
# ============================================================================
# TEST FUNCTION - Comprehensive testing of all functionality
# ============================================================================
def test_todo_list():
    print("=== Testing To-Do List Implementation ===\n")
    # ========================================
    # Test 1: Create a new to-do list
    # ========================================
    todo = ToDoList("School Tasks")
    # ========================================
    # Test 2: adding tasks
    # ========================================
    print("1. Adding tasks...")
    todo.add_task("Study for math exam")
    todo.add_task("Write history essay")
    todo.add_task("Submit science project")
    todo.add_task("Read chapter 5")
    # ========================================
    # Test 3: viewing all tasks
    # ========================================
    print("\n2. Viewing all tasks:")
    todo.view_all_tasks()
    # ========================================
    # Test 4: completing tasks
    # ========================================
    print("\n3. Completing some tasks...")
    todo.complete_task(2)  # Complete "Write history essay"
    todo.complete_task(4)  # Complete "Read chapter 5"
    # ========================================
    # Test 5: view after completion
    # ========================================
    print("\n4. Viewing tasks after completion:")
    todo.view_all_tasks()
    # ========================================
    # Test 6: removing tasks
    # ========================================
    print("\n5. Removing a task...")
    todo.remove_task(3)  # Remove "Submit science project"
    todo.view_all_tasks()
    # ========================================
    # Test 7: edge cases
    # ========================================
    print("\n6. Testing edge cases...")
    print("Trying to complete task at invalid position:")
    result = todo.complete_task(10)  # Position doesn't exist
    print(f"Result: {result}")
    print("\nTrying to remove task at invalid position:")
    result = todo.remove_task(0)  # Position is invalid
    print(f"Result: {result}")
    # ========================================
    # Test 8: Bonus methods
    # ========================================
    print("\n7. Testing bonus methods...")
    print("\nViewing incomplete tasks:")
    todo.view_incomplete_tasks()
    print(f"\nTotal task count: {todo.get_task_count()}")
    todo.get_completion_stats()
    print("\n=== Test completed! ===")
# ============================================================================
# RUN THE TESTS
# ============================================================================
test_todo_list()