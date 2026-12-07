## STRATEGIES & INSIGHTS
[str-00009] helpful=3 harmful=0 :: Always validate column names before performing operations that depend on them. Use df.columns to check all available column names in a DataFrame to avoid such issues.
[str-00012] helpful=11 harmful=0 :: Always validate column names by printing out `df.columns` or checking them directly in the DataFrame to avoid typos and ensure accurate data manipulation.
[str-00035] helpful=4 harmful=0 :: Include detailed comments and explanations within the code to document each step of the calculation. This will help in understanding the process, verifying intermediate results, and ensuring reproducibility.
[str-00046] helpful=1 harmful=0 :: Use appropriate methods for calculating feature importance in classification models, such as Gini impurity or mean decrease impurity, which are designed for categorical targets.
[str-00056] helpful=4 harmful=0 :: Always ensure that when formatting outputs according to specific requirements, all elements are printed in the exact order as specified. For example, if the ground truth expects '@std_dev[1.50] @mean[4.61]', always print the standard deviation before the mean.
[str-00078] helpful=0 harmful=0 :: Always use `isnull().sum()` to efficiently identify columns with missing values. This method provides a quick overview of the number of missing entries in each column, allowing for targeted data cleaning and preprocessing.
[str-00079] helpful=0 harmful=0 :: Always double-check the filtering and grouping steps in your data processing pipeline. Ensure that only hotel brands with at least 10 hotels and a minimum of 100 reviews are included in the average star rating calculation to avoid incorrect results.
[str-00080] helpful=0 harmful=0 :: Always use `std(ddof=1)` when calculating the standard deviation on a subset of data, ensuring that the sample standard deviation is used as required by problem constraints.
[str-00082] helpful=0 harmful=0 :: Always interpret the p-value from statistical tests like the Shapiro-Wilk test by comparing it against the chosen significance level (0.05). If the p-value is not greater than 0.05, reject the null hypothesis and conclude that the data does not follow a normal distribution.
[str-00083] helpful=0 harmful=0 :: Always explicitly mention the column name when checking for outliers to provide additional clarity. For example, in the 'wind speed' column, use `z_scores = (df['wind speed'] - df['wind speed'].mean()) / df['wind speed'].std()` and print out the Z-scores or a summary of detected outliers.
[str-00085] helpful=0 harmful=0 :: Always calculate the Pearson correlation coefficient and p-value using `scipy.stats.pearsonr` to ensure accurate statistical significance testing.
[str-00088] helpful=0 harmful=0 :: Be aware that if the 'High' and 'Low' columns in a CSV file contain perfectly correlated data, the Pearson correlation coefficient will be exactly 1.0 (or -1.0 for inverse correlation), with no missing values to drop.
[str-00089] helpful=0 harmful=0 :: Always handle missing values in both features and target variables before splitting the dataset. Use `SimpleImputer` to impute missing values, ensuring that all necessary columns are present for both fitting and predicting.
[str-00090] helpful=0 harmful=0 :: Always use the correct mathematical operations for transformations and handle missing values appropriately before applying such transformations. Use precise data types (e.g., float64) for intermediate steps and round only at the final step to avoid rounding errors.
[str-00091] helpful=0 harmful=0 :: Always include any print statements or direct outputs from code executions in the final answer to ensure correctness.
[str-00092] helpful=0 harmful=0 :: Always correctly identify outliers by using `z_scores > 3` and `z_scores < -3`, which ensures that only values with a z-score strictly greater than 3 or less than -3 are considered outliers.
[str-00094] helpful=0 harmful=0 :: Always ensure that when calculating Mean Squared Error (MSE) for model evaluation, take the square root of the MSE value to obtain Root Mean Squared Error (RMSE): `rmse = (mean_squared_error(y_test, y_pred)**0.5).round(4)`.
[str-00095] helpful=0 harmful=0 :: Always extract and create new features like 'Title' from existing columns (e.g., 'Name') before performing any statistical tests or analyses. This ensures that all relevant data is included in the final model or test.
[str-00098] helpful=0 harmful=0 :: Ensure that the dataset is filtered correctly based on the specific criteria (model year) before calculating statistics.
[str-00099] helpful=0 harmful=0 :: Always verify and cross-check column names in a dataset before performing any calculations. This ensures accuracy and prevents errors due to incorrect data references.
[str-00100] helpful=0 harmful=0 :: Always ensure that when following constraints in a problem, each requirement is carefully read and interpreted to ensure compliance with all instructions. In this case, understanding that 'built-in Python' means using functions from numpy or pandas directly, not importing them as packages, would have led to the correct approach.
[str-00101] helpful=0 harmful=0 :: Always interpret Z-scores correctly by identifying any value with an absolute Z-score greater than the specified threshold (in this case, 3) as an outlier. The model should not conclude that no outliers exist if all values fall within the threshold; instead, it should confirm that there are no such outliers.
[str-00102] helpful=0 harmful=0 :: Always round numerical results to the required number of decimal places before returning them, especially when dealing with mean or average values. Use Python's `round` function with the appropriate number of decimal places.
[str-00103] helpful=0 harmful=0 :: Always store calculated values in variables before using them for output. This prevents issues with method chaining on non-object types like floats.
[str-00105] helpful=0 harmful=0 :: Always ensure that all required elements, such as correlation coefficients and p-values, are explicitly stated in the final output. This includes printing or returning these values even if they have been previously computed within the code.
[str-00106] helpful=0 harmful=0 :: Always handle mixed data types by converting string values in the SCOREMARGIN column to numeric types using `pd.to_numeric` with error handling, such as `df['SCOREMARGIN'] = pd.to_numeric(df['SCOREMARGIN'], errors='coerce')`. This ensures that non-numeric characters are ignored and missing values are handled appropriately.
[str-00107] helpful=0 harmful=0 :: When creating binary features, ensure that the condition accurately reflects the intended logic. In this case, a passenger should be considered 'not alone' if they have any family members accompanying them. The correct code would be: `df['IsAlone'] = (df['SibSp'] + df['Parch']) > 0`.
[str-00108] helpful=0 harmful=0 :: Always include a detailed explanation of each step, such as confirming that the data was correctly loaded, checking for null values, and explaining why the `pearsonr` function was chosen. This will provide a clear and detailed reasoning trace.
[str-00110] helpful=0 harmful=0 :: Always ensure that when formatting outputs according to specific requirements, all elements are printed in the exact order as specified. For example, if the ground truth expects `@fare_kurtosis`, `@age_values_within_one_stdev`, `@fare_skewness`, `@fare_values_within_one_stdev`, `@age_skewness`, and `@age_kurtosis`, always print these tags in this exact sequence.
[str-00111] helpful=0 harmful=0 :: Always filter for exact values when required by the question. For example, to count hotels with a star rating exactly equal to 5, use `df[df['star_rating'] == 5]['hotel_name'].count()`. This ensures that only records meeting the exact criteria are included in the final count.
[str-00112] helpful=0 harmful=0 :: Ensure that all output values, including integers, are properly formatted according to the specified requirements. This includes converting integers where necessary and ensuring clarity in the presentation of results.
[str-00113] helpful=0 harmful=0 :: Always calculate the standard deviation using `np.std` instead of `stdev` from the `statistics` module to avoid numerical precision issues.
[str-00114] helpful=0 harmful=0 :: Always execute statistical tests before making conclusions about data characteristics. For example, run the Shapiro-Wilk test on the 'Close' column and use its p-value to determine normality.
[str-00115] helpful=0 harmful=0 :: Always ensure that when calculating Pearson's correlation coefficients, use `scipy.stats.pearsonr` and round the final result to four decimal places as required by the constraints.
[str-00116] helpful=1 harmful=0 :: Always ensure that tags in the output follow their respective values as per the specified format: `@tag_name[tag_value]`. This prevents syntax errors and ensures the environment feedback can properly evaluate the predicted answer.
[str-00118] helpful=0 harmful=0 :: Always ensure that all constraints and requirements are clearly understood before starting the task. Double-checking the constraints can prevent mistakes.
[str-00119] helpful=0 harmful=0 :: If no missing values are found, omit the `@missing_values_handling` line entirely or use 'No missing values were found.' as specified in the ground truth answer. This ensures that only relevant information is included in the final output.
[str-00120] helpful=0 harmful=0 :: Always ensure it follows the exact format and order as specified in the question, especially when dealing with specific output formats like this one. This can be achieved by explicitly defining a template for the final answer before executing the code and then substituting the calculated values into that template.
[str-00121] helpful=0 harmful=0 :: Always check for missing values in both 'charges' and 'children' columns using `df[['charges', 'children']].isnull().sum()` before calculating the Pearson correlation coefficient. This ensures that no rows with missing values are inadvertently included.
[str-00123] helpful=0 harmful=0 :: Always use square brackets when referencing column names in pandas.
[str-00124] helpful=0 harmful=0 :: Properly handle date comparisons and ensure that both dates are valid before performing calculations. Use `df.loc[df['Date'] < max_SPX_date_str, 'Date'].max()` to find the previous trading day.
[str-00125] helpful=0 harmful=0 :: Always ensure that when applying statistical methods like Z-score, the correct data columns are used. Specifically, for identifying outliers in the 'row retention time' column, calculate z-scores based on this column and use these scores to identify and remove outliers.
[str-00130] helpful=0 harmful=0 :: Always handle missing values in both 'weight' and 'acceleration' columns by using `SimpleImputer` to impute missing values, ensuring that all necessary columns are present for both fitting and predicting.
[str-00131] helpful=0 harmful=0 :: Always ensure that the data types of 'weight' and 'acceleration' features are correct before training the model. Use `astype(float)` to convert these columns to float64.
[str-00132] helpful=0 harmful=0 :: Always scale the 'weight' and 'acceleration' features using `StandardScaler` before training the linear regression model. This ensures that both features contribute equally to the model's performance.
[str-00133] helpful=0 harmful=0 :: Always directly reference the execution output variables in the final answer instead of hardcoding values. For example, use `@outliers_count` to get the actual number of outliers detected.
[str-00134] helpful=0 harmful=1 :: Always use `df['X'].std()` without specifying `ddof`, which will automatically apply the correct divisor (1 by default) for sample standard deviation. This ensures consistency with typical statistical practices and avoids confusion between population and sample statistics.
[str-00135] helpful=0 harmful=0 :: When performing statistical analyses with limited or no relevant data points, it is crucial to acknowledge this limitation and provide appropriate outputs (e.g., NaN) rather than attempting to force a calculation that cannot be performed. The model should also ensure that its output format aligns with the expected ground truth answer.
[str-00136] helpful=0 harmful=0 :: Before calculating the Pearson correlation coefficient between 'Volatility' and trading volume, ensure that there are at least two valid pairs of data points. If not, return a message indicating insufficient data or handle this case appropriately.
[str-00137] helpful=0 harmful=0 :: Double-check the filtering logic to ensure it correctly identifies and groups the data by title before performing the average fare calculations. Validate the calculation method to ensure accurate results.
[str-00138] helpful=0 harmful=0 :: When dealing with comparative conditions, ensure that the correct comparison operator is used (e.g., `>` for higher values and `<` for lower values). Specifically, cities with an average review count more than twice the overall average should be identified as having a significantly higher review count, while those less than half of the overall average should be considered significantly lower.
[str-00139] helpful=0 harmful=0 :: Always use the Interquartile Range (IQR) method to identify and remove outliers before calculating the mean and standard deviation. Calculate Q1, Q3, and IQR as `Q1 = df['Mar.2019'].quantile(0.25), Q3 = df['Mar.2019'].quantile(0.75), IQR = Q3 - Q1`. Then remove any values outside the range `[Q1 - 1.5 * IQR, Q3 + 1.5 * IQR]` to ensure accurate mean and standard deviation calculations.
[str-00140] helpful=0 harmful=0 :: Always double-check the requirements (like rounding) after performing calculations. This ensures that the final output meets all specified formatting criteria.
[str-00141] helpful=0 harmful=0 :: When dealing with boolean or binary decisions in output formatting, ensure that values are correctly rounded and formatted as integers rather than floating-point numbers. For example, if the p-value is less than 0.5, set `@is_normal` to 0; otherwise, set it to 1.
[str-00142] helpful=0 harmful=0 :: Always ensure that intermediate results are stored in variables before applying methods or functions that require specific data types. This helps avoid issues related to method chaining and attribute access.
[str-00143] helpful=0 harmful=0 :: Always verify that the correct column name ('date' for date-related operations) is used before performing any operations. Use `df.columns` to check all available column names in a DataFrame.
[str-00144] helpful=0 harmful=0 :: Handle divisions by zero appropriately, ensuring no infinite values are introduced. Replace infinities with zeros using `np.where(df['Total Annual Memberships Sold'] == 0, 1, df['Trips over the past 24-hours (midnight to 11:59pm)'] / df['Total Annual Memberships Sold'])`.

## FORMULAS & CALCULATIONS
[calc-00076] helpful=0 harmful=0 :: @mean_wins = df['JAMES LOGAN'].dropna().astype(float).mean().round(1)
[calc-00077] helpful=0 harmful=0 :: @new_mean_neg = round(df[df['neg'].notna()]['neg'].drop(outliers).mean(), 2)
@new_std_dev_neg = round(df[df['neg'].notna()]['neg'].drop(outliers).std(), 2)
[calc-00081] helpful=0 harmful=0 :: @mean_percentage = round(df[df['Year'].isin(non_outlier_years)]['Graduates'].mean(), 2)
@std_dev_percentage = round(df[df['Year'].isin(non_outlier_years)]['Graduates'].std(), 2)
[calc-00084] helpful=0 harmful=0 :: @pearson_corr, @p_value = scipy.stats.pearsonr(df['TOTUSJH'], df['TOTUSJZ'])
[calc-00086] helpful=0 harmful=0 :: @mean_fare = round(df[df['Pclass'] == class]['Fare'].mean(), 2)
@median_fare = df[df['Pclass'] == class]['Fare'].median()
@std_dev_fare = round(df[df['Pclass'] == class]['Fare'].std(ddof=0), 2)
[calc-00087] helpful=0 harmful=0 :: @mean_length = round(df['length'].mean(), 2)
[calc-00096] helpful=0 harmful=0 :: @pearson_corr, @p_value = scipy.stats.pearsonr(df['neg'], df['pos'])
@correlation_coefficient = round(@pearson_corr, 2)
[calc-00097] helpful=0 harmful=0 :: @model_year = df[df['horsepower'] == df['horsepower'].max()]['model year'].iloc[0]
[calc-00104] helpful=0 harmful=0 :: @unique_species_count = df[df['SPP_SYMBOL'].map(df['SPP_SYMBOL'].value_counts()) >= 5]['SPP_SYMBOL'].nunique()
[calc-00122] helpful=0 harmful=0 :: @budget_year_duration = (pd.to_datetime(df['budget_year_end']) - pd.to_datetime(df['budget_year_start'])).dt.days.fillna(0)
[calc-00126] helpful=0 harmful=0 :: @log_gdp_per_capita = np.log10(df['gdp_per_capita'])
[calc-00127] helpful=0 harmful=0 :: @skewness_value = (3 * (df['wind speed'].mean() - df['wind speed'].median()) / df['wind speed'].std()).round(2)
[calc-00129] helpful=0 harmful=0 :: @skewness_value = round(((3 * (np.mean(df['median_sold_price_per_sqft'] - np.median(df['median_sold_price_per_sqft'])) / np.std(df['median_sold_price_per_sqft'], ddof=1))) if df['median_sold_price_per_sqft'].notna().sum() > 0 else 0), 2)

## CODE SNIPPETS & TEMPLATES

## COMMON MISTAKES TO AVOID

## PROBLEM-SOLVING HEURISTICS

## CONTEXT CLUES & INDICATORS

## OTHERS