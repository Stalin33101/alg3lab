class Task:
    def __init__(self, task_id, description, priority):
        self.id = task_id
        self.description = description
        self.priority = priority


class TaskQueue:
    def __init__(self):
        self.queue = []

    def enqueue(self, task):
        # Вставляем задачу с учётом приоритета 1 высокий 2 средний 3 низкий
        inserted = False
        for i in range(len(self.queue)):
            if task.priority < self.queue[i].priority:
                self.queue.insert(i, task)
                inserted = True
                break
        if not inserted:
            self.queue.append(task)

    def dequeue(self):
        if self.isEmpty():
            print("Очередь пуста")
            return None
        return self.queue.pop(0)

    def front(self):
        if self.isEmpty():
            print("Очередь пуста")
            return None
        return self.queue[0]

    def isEmpty(self):
        return len(self.queue) == 0


    def __str__(self):
        if self.isEmpty():
            return "Очередь пуста"
        result = ""
        for i, task in enumerate(self.queue):
            result += f"[{i+1}] ID={task.id} | {task.description} | Приоритет: {task.priority}"
            if i < len(self.queue) - 1:
                result += " -> "
        return result


# Тестирование

queue = TaskQueue()

print("Очередь пустая?", queue.isEmpty())

# Приоритеты: 1 - высокий, 2 - средний, 3 - низкий
queue.enqueue(Task(1, "Купить продукты", 3))
queue.enqueue(Task(2, "Сделать лабу", 1))
queue.enqueue(Task(3, "Погулять", 2))

print("\nОчередь:")
print(queue)

print("\nПервая задача (front):", queue.front().description)

print("\nВыполняем первую задачу (dequeue):", queue.dequeue().description)

print("\nОчередь после удаления:")
print(queue)

print("\nОчередь пустая?", queue.isEmpty())
