
def selection_sort(arr):

    
    for current_index, current_number in enumerate(arr):
        if len(arr) < 1 or len(arr) == current_index + 1:
            return arr
        min_index = current_index
        
        for index, number in enumerate(arr[current_index + 1:], current_index + 1):
       
            if number < current_number:
                current_number = number
                min_index = index
        
            
        if current_index != min_index:
            arr[current_index], arr[min_index] = arr[min_index], arr[current_index]
        


