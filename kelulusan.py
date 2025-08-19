from pycaret.classification import load_model, predict_model
from sklearn.metrics import accuracy_score, precision_score
import time
import tracemalloc

class Kelulusan:
    @staticmethod
    def measure_memory(func):
        tracemalloc.start()
        start = tracemalloc.take_snapshot()
        
        result = func()
        
        end = tracemalloc.take_snapshot()
        tracemalloc.stop()
        
        memory_diff = end.compare_to(start, 'lineno')
        return max(0, sum(stat.size_diff for stat in memory_diff))

    def decisionTree(data): 
        model = load_model('Model/dt_model')
        start_time = time.time()
        
        def prediction_process():
            predDT = predict_model(model, data=data)
            y_pred = predDT['prediction_label']
            y_test = data['STATUS']
            
            accuracy = accuracy_score(y_test, y_pred)
            precision = precision_score(y_test, y_pred, average='weighted')
            return accuracy, precision, y_pred
            
        memory_usage = Kelulusan.measure_memory(prediction_process)
        accuracy, precision, _ = prediction_process()
        
        end_time = time.time()
        time_taken = end_time - start_time

        response = {
            'acuracy': accuracy, 
            'precision': precision, 
            'time': time_taken,
            'memory': memory_usage 
        }
        return response

    def knn(data): 
        model = load_model('Model/knn_model')
        start_time = time.time()
        
        def prediction_process():
            predKNN = predict_model(model, data=data)
            y_pred = predKNN['prediction_label']
            y_test = data['STATUS']
            
            accuracy = accuracy_score(y_test, y_pred)
            precision = precision_score(y_test, y_pred, average='weighted')
            return accuracy, precision, y_pred
            
        memory_usage = Kelulusan.measure_memory(prediction_process)
        accuracy, precision, _ = prediction_process()
        
        end_time = time.time()
        time_taken = end_time - start_time

        response = {
            'acuracy': accuracy, 
            'precision': precision, 
            'time': time_taken,
            'memory': memory_usage 
        }
        return response

    def lr(data): 
        model = load_model('Model/LR_model')
        start_time = time.time()
        
        def prediction_process():
            predLR = predict_model(model, data=data)
            y_pred = predLR['prediction_label']
            y_test = data['STATUS']
            
            accuracy = accuracy_score(y_test, y_pred)
            precision = precision_score(y_test, y_pred, average='weighted')
            return accuracy, precision, y_pred
            
        memory_usage = Kelulusan.measure_memory(prediction_process)
        accuracy, precision, _ = prediction_process()
        
        end_time = time.time()
        time_taken = end_time - start_time
        
        response = {
            'accuracy': accuracy,
            'precision': precision,  
            'time': time_taken,
            'memory': memory_usage 
        }
        return response
