import pandas as pd
import numpy as np
import random

def generate_side_channel_dataset(num_samples=10000):
    np.random.seed(42)
    
    operations = ["AND", "OR", "XOR", "LOAD", "STORE", "AES_SBOX"]
    op_weights = [0.15, 0.15, 0.15, 0.15, 0.15, 0.25]
    
    data = []
    
    for i in range(num_samples):
        input_bit = random.randint(0, 1)
        operation_type = np.random.choice(operations, p=op_weights)
        
        # Base characteristics
        if operation_type == "AES_SBOX":
            base_time = np.random.normal(90, 10)
            base_power_0 = np.random.normal(3.5, 0.3)
            base_power_1 = np.random.normal(6.5, 0.5)
            base_switching_0 = np.random.normal(300, 50)
            base_switching_1 = np.random.normal(550, 50)
            base_leakage = "high"
        else:
            base_time = np.random.normal(65, 8)
            base_power_0 = np.random.normal(2.0, 0.2)
            base_power_1 = np.random.normal(3.8, 0.3)
            base_switching_0 = np.random.normal(40, 10)
            base_switching_1 = np.random.normal(190, 20)
            base_leakage = "medium" if input_bit == 1 else "low"
        
        # Apply bit-specific variations
        if input_bit == 0:
            power_mW = max(1.0, min(8.0, base_power_0))
            switching_activity = max(10, min(700, base_switching_0))
        else:
            power_mW = max(1.0, min(8.0, base_power_1))
            switching_activity = max(10, min(700, base_switching_1))
        
        # Countermeasures
        constant_time_flag = random.random() < 0.4
        dummy_operation_added = random.random() < 0.3
        
        # Apply constant-time countermeasure
        if constant_time_flag:
            timestamp_ns = 100
            if base_leakage == "high":
                leakage_level = "medium"
            elif base_leakage == "medium":
                leakage_level = "low"
            else:
                leakage_level = "low"
        else:
            timestamp_ns = max(40, min(200, base_time))
            leakage_level = base_leakage
        
        # Apply dummy operation countermeasure
        if dummy_operation_added:
            power_mW += random.uniform(0.2, 0.8)
            switching_activity += random.randint(20, 60)
        
        # Ensure bounds
        timestamp_ns = max(40, min(200, timestamp_ns))
        power_mW = max(1.0, min(8.0, power_mW))
        switching_activity = max(10, min(700, int(switching_activity)))
        
        # Masked value
        masked_value = input_bit ^ random.randint(0, 1) if constant_time_flag else input_bit
        
        data.append([
            input_bit, operation_type, round(timestamp_ns, 1), 
            round(power_mW, 2), switching_activity, leakage_level,
            masked_value, dummy_operation_added, constant_time_flag
        ])
    
    return pd.DataFrame(data, columns=[
        'input_bit', 'operation_type', 'timestamp_ns', 'power_mW',
        'switching_activity', 'leakage_level', 'masked_value',
        'dummy_operation_added', 'constant_time_flag'
    ])

# Generate and save
dataset = generate_side_channel_dataset(10000)
dataset.to_csv('iot_side_channel_dataset.csv', index=False)
print("Dataset saved as 'iot_side_channel_dataset.csv'")