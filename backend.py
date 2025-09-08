from collections import deque
from database import (
    init_db,
    add_task_db,
    complete_task_db,
    undo_task_db,
    delete_task_db,
    load_tasks_db,
    update_priority_db
)

# Initialize database
init_db()

class TaskNode:
    def __init__(self, task, priority):
        self.task = task
        self.priority = priority
        self.next = None

class TaskList:
    def __init__(self):
        self.head = None

    def add_task(self, task, priority):
        if self.find_task(task):
            return
        new_node = TaskNode(task, priority)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

    def remove_task(self, task):
        current = self.head
        prev = None
        while current:
            if current.task == task:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                return True
            prev = current
            current = current.next
        return False

    def find_task(self, task_name):
        current = self.head
        while current:
            if current.task == task_name:
                return current
            current = current.next
        return None

    def get_tasks_sorted(self):
        tasks_list = []
        current = self.head
        while current:
            tasks_list.append((current.task, current.priority))
            current = current.next
        priority_order = {"High": 1, "Medium": 2, "Low": 3}
        tasks_list.sort(key=lambda x: priority_order.get(x[1], 4))
        return tasks_list


# Globals
task_queue = deque()
completed_stack = []
tasks = TaskList()


def load_tasks():
    pending_tasks, completed_tasks = load_tasks_db()
    for t, p in pending_tasks:
        if not tasks.find_task(t):
            tasks.add_task(t, p)
        if t not in task_queue:
            task_queue.append(t)
    for t, p in completed_tasks:
        if (t, p) not in completed_stack:
            completed_stack.append((t, p))


def add_task(task_name, priority):
    if not tasks.find_task(task_name):
        tasks.add_task(task_name, priority)
        task_queue.append(task_name)
        add_task_db(task_name, priority)


def complete_task():
    pending = tasks.get_tasks_sorted()
    if pending:
        task, priority = pending[0]
        if task in task_queue:
            task_queue.remove(task)
        completed_stack.append((task, priority))
        tasks.remove_task(task)
        complete_task_db(task)
        return task
    return None


def undo_task():
    if completed_stack:
        undone_task, priority = completed_stack.pop()
        tasks.add_task(undone_task, priority)
        task_queue.appendleft(undone_task)
        undo_task_db(undone_task)
        return undone_task
    return None


def delete_task(task_name):
    deleted = False
    for i, (t, _) in enumerate(completed_stack):
        if t == task_name:
            completed_stack.pop(i)
            deleted = True
            break
    if tasks.remove_task(task_name):
        if task_name in task_queue:
            task_queue.remove(task_name)
        deleted = True
    if deleted:
        delete_task_db(task_name)
        return True
    return False


def update_task_priority(task_name, new_priority):
    node = tasks.find_task(task_name)
    if node:
        node.priority = new_priority
        update_priority_db(task_name, new_priority)
        return True
    return False


# ✅ Wrapper functions for app.py
def get_tasks_sorted():
    return tasks.get_tasks_sorted()

def get_completed():
    return completed_stack
