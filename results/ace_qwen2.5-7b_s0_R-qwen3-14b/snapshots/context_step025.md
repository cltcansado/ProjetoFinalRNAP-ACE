## STRATEGIES & INSIGHTS
[str-00003] helpful=0 harmful=0 :: Always verify the actual column names in the dataset before performing any analysis. Relying solely on the question's wording can lead to errors if the data's structure differs from expectations. Checking the dataset's schema is a critical step in data preprocessing.
[str-00005] helpful=0 harmful=0 :: Always use the full datetime object when performing time-based categorizations. Extract both the hour and minute components to ensure accurate classification, especially for categories that span multiple hours.
[str-00007] helpful=0 harmful=0 :: Always check the documentation of functions from external libraries, such as `scipy.stats`, for supported parameters. If an error occurs due to unexpected parameters, adjust your code accordingly.
[str-00008] helpful=0 harmful=0 :: Always ensure that the statistical test used matches the one explicitly requested in the problem. In this case, the Kolmogorov-Smirnov test must be used, not the D’Agostino-Pearson test.
[str-00009] helpful=2 harmful=0 :: Always double-check the exact column names before using them in code. This step is crucial to avoid errors such as KeyErrors and ensures that the correct data is being analyzed.
[str-00011] helpful=0 harmful=0 :: When applying the IQR method for outlier detection, always calculate Q1 and Q3 accurately using the `quantile` function from pandas. Then determine the lower and upper bounds as Q1 - 1.5 * IQR and Q3 + 1.5 * IQR, respectively. Filtering out values outside these bounds ensures that only valid data is used for further analysis.
[str-00013] helpful=0 harmful=0 :: Always use the `skew()` method from pandas to calculate skewness. Ensure that the correct column is selected, as this function operates directly on DataFrame columns.
[str-00014] helpful=0 harmful=0 :: Always subset the fare data by passenger class before applying statistical tests like the Shapiro-Wilk Test. Ensure that each test is conducted independently on the fare data of a specific passenger class to maintain accuracy.
[str-00016] helpful=0 harmful=0 :: Always verify the data format (e.g., whether values are in percentages or decimals) before performing calculations. This ensures that the results are accurate and align with the actual data representation.
[str-00017] helpful=0 harmful=0 :: Always ensure that the calculated p-value is compared against the significance level (0.05) to accurately determine statistical significance. Incorrectly marking a correlation as significant when it is not can lead to false conclusions.
[str-00019] helpful=0 harmful=0 :: Always verify the consistency of your dataset across all calculations, ensuring that no modifications or subsets are inadvertently applied. Regularly cross-verify intermediate and final results against ground truth values to catch any discrepancies early.
[str-00020] helpful=0 harmful=0 :: Always ensure that your final answer strictly adheres to the required format and matches the ground truth in terms of what is included or excluded. Even if additional information is correctly calculated, it should only be reported if explicitly required by the question or ground truth.
[str-00021] helpful=0 harmful=0 :: Always ensure that your dictionary keys in the final answer strictly adhere to the specified format. For example, if the question requires keys like 'month_1', 'month_2', ..., 'month_12', transform numeric month keys into these string formats before outputting the result.
[str-00022] helpful=0 harmful=0 :: Always verify the presence of data in a filtered DataFrame by checking if any rows are present before performing calculations. Use `df.empty` to check for an empty DataFrame and handle cases where no data is available appropriately.
[str-00024] helpful=0 harmful=0 :: Before calculating correlations or other statistical measures, always convert non-numeric data in the relevant columns to numeric types using `pd.to_numeric()` with error handling (e.g., `errors='coerce'`). This ensures that only valid numerical values are used in calculations.

## FORMULAS & CALCULATIONS
[calc-00004] helpful=0 harmful=0 :: To calculate the Pearson correlation coefficient (r) between two variables, use the following formula: r = Σ[(xi - x̄)(yi - ȳ)] / √[Σ(xi - x̄)² * Σ(yi - ȳ)²], where xi and yi are individual sample points indexed with i, x̄ is the mean of x values, and ȳ is the mean of y values.
[calc-00010] helpful=0 harmful=0 :: To calculate the mean of 'FamilySize' and round it to two decimal places: mean = sum(FamilySize) / count(FamilySize); rounded_mean = round(mean, 2)
[calc-00012] helpful=0 harmful=0 :: To calculate the standard deviation of a cleaned dataset (after removing outliers), use the formula: std_dev = sqrt(Σ((x - mean)²) / n), where x is each value in the cleaned dataset, mean is the calculated mean, and n is the number of values in the cleaned dataset.
[calc-00015] helpful=0 harmful=0 :: To calculate Pearson's moment coefficient of skewness, use the formula: skewness = (3 * mean - median) / standard_deviation. Ensure that you first compute the mean and median of the 'Fare' column after dropping null values, then divide by the standard deviation calculated from the same data.
[calc-00018] helpful=0 harmful=0 :: To calculate the mean of LoanAmount for individuals with 'Graduate' and 'Not Graduate' educational backgrounds separately, use the following formulas: 

mean_graduate = sum(LoanAmount[Education == 'Graduate']) / count(LoanAmount[Education == 'Graduate']);
mean_not_graduate = sum(LoanAmount[Education == 'Not Graduate']) / count(LoanAmount[Education == 'Not Graduate']).
[calc-00023] helpful=0 harmful=0 :: To calculate the mean and standard deviation of the 'TotalIncome' column using Pandas, use the following formulas: mean = df['TotalIncome'].mean(); std_dev = df['TotalIncome'].std(); rounded_mean = round(mean, 2); rounded_std_dev = round(std_dev, 2)
[calc-00025] helpful=0 harmful=0 :: To handle NaN values in the 'Volume' column before calculating Z-scores: df['Volume'] = df['Volume'].fillna(0) or df['Volume'] = df['Volume'].interpolate() to ensure that the mean and standard deviation are computed on a complete dataset.

## CODE SNIPPETS & TEMPLATES

## COMMON MISTAKES TO AVOID
[err-00001] helpful=0 harmful=0 :: Always check if the R-squared value meets the specified threshold before classifying the model's goodness of fit. For example, ensure that the calculated R-squared is greater than or equal to 0.7.
[err-00002] helpful=0 harmful=0 :: Always round the final mean squared error (MSE) to exactly two decimal places using proper rounding functions, such as `round(mse, 2)`, and ensure that all intermediate steps are performed with sufficient numerical precision.
[err-00006] helpful=0 harmful=0 :: Avoid misclassifying timestamps by incorrectly using only the hour component when categorizing based on both hour and minute. Ensure that your logic checks the exact minute ranges as specified in the problem statement.

## PROBLEM-SOLVING HEURISTICS

## CONTEXT CLUES & INDICATORS

## OTHERS