## STRATEGIES & INSIGHTS
[str-00003] helpful=0 harmful=0 :: Always ensure that when dealing with categorical data (string types), filter out non-relevant data types before performing any checks for missing values. Sorting and removing duplicates can help in presenting a clean output.
[str-00007] helpful=1 harmful=0 :: Always validate the relevance of selected features before training a model. Ensure that 'weight' and 'acceleration' are strongly correlated with 'mpg' by performing correlation analysis or feature importance checks.
[str-00014] helpful=0 harmful=0 :: Always validate input data against expected schema, especially when dealing with datasets that may have different structures or missing columns. This ensures that subsequent steps are based on correct and complete data.
[str-00016] helpful=0 harmful=0 :: Always compare the obtained p-value from the Kolmogorov-Smirnov test with the significance level (0.05) to determine if the data is normally distributed.
[str-00017] helpful=1 harmful=0 :: Always perform a preliminary check to confirm that all required modules (e.g., pandas, numpy, scipy) are available and correctly named before running any operations. This ensures that the code will not encounter `NameError` due to missing imports.
[str-00018] helpful=0 harmful=0 :: Always ensure that when calculating RMSE using Scikit-learn's `mean_squared_error` function, do not include the `squared=False` argument. The correct approach is to simply call `mean_squared_error(y_test, y_pred)` without any additional arguments.
[str-00020] helpful=0 harmful=0 :: If the Shapiro-Wilk test indicates that the RHO_OLD column does not follow a normal distribution (p-value < 0.05), consider applying transformations such as logarithmic or Box-Cox to normalize the data, or use non-parametric methods for further analysis.
[str-00022] helpful=0 harmful=0 :: Always validate that you are using the correct column names when performing operations on a DataFrame to avoid errors. Double-checking the column names before running any calculations is crucial.
[str-00023] helpful=0 harmful=0 :: Always ensure that all output values are ordered according to the required format specified in the question. This can be achieved by explicitly checking and reordering the values before printing them out.
[str-00027] helpful=0 harmful=0 :: Always correctly interpret the p-value from statistical tests like t-tests relative to the significance level. If the p-value is greater than or equal to the alpha (0.05), it means there is no significant difference between the groups being compared.
[str-00029] helpful=0 harmful=0 :: Always use a metric that is meaningful in the context of the problem, such as R-squared or Mean Absolute Error (MAE), for calculating model accuracy. This ensures the accuracy score is normalized and interpretable.

## FORMULAS & CALCULATIONS
[calc-00001] helpful=0 harmful=0 :: 1. Impute missing 'horsepower' values with the mean horsepower value.
2. Apply a natural logarithm (log base e) transformation to each non-missing 'horsepower' value.
3. Calculate the mean and standard deviation of the transformed 'horsepower' column.
[calc-00004] helpful=0 harmful=0 :: 1. Sort the 'Date' column in ascending order before identifying max_SPX_date and calculating percentage change.
[calc-00005] helpful=0 harmful=0 :: 4. Ensure that the output values are ordered as follows: @median_charges_outliers[40974.16] @mean_charges_outliers[42103.95] @total_outliers[139]. This can be achieved by explicitly ordering the output strings according to the required format.
[calc-00006] helpful=0 harmful=0 :: 4. Use `value_counts` on the 'Price Category' column after categorizing with `pd.cut` to get accurate counts for each category before calculating proportions.
[calc-00008] helpful=0 harmful=0 :: 4. Generate only the mean values for each displacement value as specified in the ground truth answer, and provide those values in the correct format without including the median values. The output should be formatted exactly as required: @mean1[28.73], @median1[28.00] ...
[calc-00009] helpful=1 harmful=2 :: 1. Calculate the mean and median values using built-in Python functions, but apply rounding to two decimal places only for the mean value.
[calc-00010] helpful=0 harmful=0 :: 1. Calculate the Pearson correlation coefficient between 'number_of_reviews' and 'bubble_score' for each star rating category (below3, between3and4, above4) using only non-null values.
[calc-00011] helpful=0 harmful=0 :: 2. Ensure the correlation coefficients are rounded to two decimal places before reporting.
[calc-00012] helpful=0 harmful=0 :: 1. Verify that the 'diameter' and 'rings' columns are correctly selected from the abalone dataset before calculating the Pearson correlation coefficient.
[calc-00013] helpful=0 harmful=0 :: 2. Double-check the implementation of the `pearsonr` function from `scipy.stats` to ensure it is being used correctly with the selected columns.
[calc-00015] helpful=0 harmful=0 :: 1. Perform a preliminary check to verify the presence and correct names of the required columns ('review_count' and 'bubble_score') before attempting any calculations using `df.columns`.
[calc-00019] helpful=0 harmful=0 :: 4. Explicitly label the mean and standard deviation when presenting the 'Daily Return' results: `@daily_return_mean[<mean_value>], @daily_return_std[<std_value>]`.
[calc-00021] helpful=0 harmful=0 :: 4. Calculate the mean and standard deviation of the 'importance.score' column, ensuring that these values are correctly placed in their respective placeholders: `@importance_score_mean[mean_value] @importance_score_std[std_dev_value]`.
[calc-00024] helpful=0 harmful=0 :: 1. Filter the DataFrame to include only rows where 'SPP_SYMBOL' appears at least 5 times: `filtered_df = df[df['SPP_SYMBOL'].map(df['SPP_SYMBOL'].value_counts()) >= 5]`. 2. Count unique SPP_SYMBOL values in the filtered DataFrame: `unique_species_count = filtered_df['SPP_SYMBOL'].nunique()`. This ensures that all steps are clearly defined and can be easily followed.
[calc-00025] helpful=0 harmful=0 :: 1. Verify that the mean value calculation for the 'Value' column is accurate by printing or logging the calculated mean before proceeding with feature engineering.
[calc-00028] helpful=0 harmful=0 :: 4. Round all calculated mean, standard deviation, minimum, and maximum values to two decimal places before presenting them in the final output.

## CODE SNIPPETS & TEMPLATES

## COMMON MISTAKES TO AVOID
[err-00002] helpful=0 harmful=0 :: Always ensure that all column names are consistently formatted and validated before performing operations on them. This can be achieved through preprocessing steps like renaming columns or using a standardized naming convention.
[err-00026] helpful=0 harmful=0 :: Always double-check the arithmetic operations and ensure that the correct values are being used in calculations. This can be done by printing intermediate results or using assertions to validate the correctness of the data.

## PROBLEM-SOLVING HEURISTICS

## CONTEXT CLUES & INDICATORS

## OTHERS