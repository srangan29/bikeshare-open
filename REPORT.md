Exercise 1 
### **Results**
| Model                  | Feature status | Validation R² | Validation MAE | Test R² | Test MAE |
| ---------------------- | -------------- | ------------- | -------------- | ------- | -------- |
| `baseline_mean`        | Before         | -0.9318       | 2002.2         | -2.1441 | 2847.7   |
| `baseline_persistence` | Before         | 0.4507        | 900.6          | 0.5099  | 840.1    |
| `ridge`                | Before         | 0.6475        | 832.9          | 0.5833  | 947.1    |
| `hgb`                  | Before         | 0.2185        | 1296.6         | -0.4975 | 1972.6   |
| `baseline_mean`        | After          | -0.9318       | 2002.2         | -2.1441 | 2847.7   |
| `baseline_persistence` | After          | 0.4507        | 900.6          | 0.5099  | 840.1    |
| `ridge`                | After          | 0.6493        | 829.9          | 0.5835  | 946.6    |
| `hgb`                  | After          | 0.2129        | 1292.6         | -0.5867 | 2034.4   |

### **Headline finding**
Ridge regression achieved the strongest overall performance, with a validation R² of 0.6493 and MAE of 829.9, and a test R² of 0.5835 and MAE of 946.6. It outperformed both baselines and the HistGradientBoosting model. However, the negative test R² for the mean baseline and HGB indicates that those models performed worse than simply predicting the test-set mean. Adding `temp_x_hum` produced a small improvement in Ridge performance (validation R² increased from 0.6475 to 0.6493, while test R² increased from 0.5833 to 0.5835), so the feature was retained.

# Exercise 4
I tried transforming the target variable with log1p to see if it could improve the performance of HistGradientBoosting (HGB), under the assumption that because rental counts have a growth trend that makes Ridge better in comparison. However, by doing this the following occured: HGB's validation R² changed from 0.5621 to 0.5546, while its MAE increased from 831.1 to 854.3. Ridge experienced a much larger decline: its R² dropped from 0.9242 to -1.9037, and its MAE increased from 342.4 to 2026.8. Because of these results, which di not help HGB and actually damaged Ridge's performance, I conclude that log1p is not a defensible improvement.

# Exercise 5
Ridge beats persistence by 0.07 R² (0.5833 vs 0.5099) and loses to it on MAE (947.1 vs 840.1 rides). Ridge is worth deploying over "yesterday again" because in most situations, a higher R^2 score is more beneficial because it addresses how much day-to-day variance the model explains over the whole test period. Considering how many test days that is (180 days), the ridge is picking up some actual weather calendar effects that persistence cannot. The MAE gap can be attributed to Persistence getting lucky that adjacent days had similar weather. Rather than abandon Ridge, it is better to focus on improving it for the days it's off rather than going for a simpler model.  

# Attribution
Model used: glm-5. Components agent-generated were the new-feature generated for exercise 1 (temperature x humidity), the transformation of target with log1p was assisted by agent as well.
the purposeful breaking of things for Exercise 2 was done manually.