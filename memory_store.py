memory_data=[]

def save_memory(entry):
    memory_data.append(entry)

def get_memory():
    return "\n".join(memory_data)