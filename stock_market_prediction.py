#!/usr/bin/env python
# coding: utf-8

# In[1]:


import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings("ignore")


import matplotlib.pyplot as plt
import seaborn as sns
sns.set_style('whitegrid')
plt.style.use("fivethirtyeight")
get_ipython().run_line_magic('matplotlib', 'inline')

import yfinance as yf
from pandas_datareader import data as pdr

# >>> IMPORTANT: Use this, NOT yf.pdr_override()

from datetime import datetime

# Tech stocks
tech_list = ['AAPL', 'GOOG', 'MSFT', 'AMZN']

end = datetime.now()
start = datetime(end.year - 1, end.month, end.day)

# Download price data
for stock in tech_list:
    globals()[stock] = yf.download(stock, start=start, end=end)

company_list = [AAPL, GOOG, MSFT, AMZN]
company_name = ["APPLE", "GOOGLE", "MICROSOFT", "AMAZON"]

for company, com_name in zip(company_list, company_name):
    company["company_name"] = com_name

df = pd.concat(company_list, axis=0)
df.tail(10)


# In[2]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
sns.set_style('whitegrid')
plt.style.use("fivethirtyeight")
get_ipython().run_line_magic('matplotlib', 'inline')

import yfinance as yf
from datetime import datetime

# Tech stocks
tech_list = ['AAPL', 'GOOG', 'MSFT', 'AMZN']

end = datetime.now()
start = datetime(end.year - 1, end.month, end.day)

# Download directly from yfinance
data = {}
for stock in tech_list:
    data[stock] = yf.download(stock, start=start, end=end)

# Convert to a list for concatenation
company_list = [data[symbol] for symbol in tech_list]
company_name = ["APPLE", "GOOGLE", "MICROSOFT", "AMAZON"]

for df, name in zip(company_list, company_name):
    df["company_name"] = name

# Combine all in one dataframe
df = pd.concat(company_list, axis=0)
df.tail(10)


# In[33]:


AAPL.describe()


# In[4]:


AMZN.info()


# In[5]:


plt.figure(figsize=(15, 10))
plt.subplots_adjust(top=1.25, bottom=1.2)

for i, company in enumerate(company_list, 1):
    plt.subplot(2, 2, i)

    # ---- FIX FOR MISSING 'Adj Close' & MULTIINDEX ----
    if isinstance(company.columns, pd.MultiIndex):
        # If MultiIndex: ('Adj Close', 'AAPL') etc.
        if 'Adj Close' in company.columns.get_level_values(0):
            series = company.xs('Adj Close', level=0, axis=1).iloc[:, 0]
        else:
            series = company.xs('Close', level=0, axis=1).iloc[:, 0]
    else:
        # Normal DataFrame fallback
        series = company.get('Adj Close', company['Close'])

    series.plot()
    plt.xlabel(None)
    plt.title(f"Closing Price of {tech_list[i - 1]}")

plt.tight_layout()
plt.show()


# In[6]:


plt.figure(figsize=(15, 10))
plt.subplots_adjust(top=1.25, bottom=1.2)

for i, company in enumerate(company_list, 1):
    plt.subplot(2, 2, i)

    # ---- Handle MultiIndex or normal columns ----
    if isinstance(company.columns, pd.MultiIndex):
        if 'Volume' in company.columns.get_level_values(0):
            # Extract ('Volume', ticker)
            series = company.xs('Volume', level=0, axis=1).iloc[:, 0]
        else:
            plt.title(f"{tech_list[i - 1]} - Volume Not Available")
            plt.xlabel(None)
            continue
    else:
        if 'Volume' in company.columns:
            series = company['Volume']
        else:
            plt.title(f"{tech_list[i - 1]} - Volume Not Available")
            plt.xlabel(None)
            continue

    # ---- Plot ----
    series.plot()
    plt.ylabel('Volume')
    plt.xlabel(None)
    plt.title(f"Daily Trading Volume — {tech_list[i - 1]}")

plt.tight_layout()
plt.show()


# In[7]:


import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------
# 1. DOWNLOAD DATA WITH auto_adjust = False
# ---------------------------------------------
tickers = ["AAPL", "GOOG", "MSFT", "AMZN"]
stock_data = {}

for t in tickers:
    df = yf.download(
        t,
        start="2020-01-01",
        end="2024-01-01",
        auto_adjust=False   # <<< IMPORTANT FIX
    )
    df.dropna(inplace=True)
    stock_data[t] = df

AAPL = stock_data["AAPL"]
GOOG = stock_data["GOOG"]
MSFT = stock_data["MSFT"]
AMZN = stock_data["AMZN"]

company_list = [AAPL, GOOG, MSFT, AMZN]

# ---------------------------------------------
# 2. MOVING AVERAGES
# ---------------------------------------------
ma_day = [10, 20, 50]

for ma in ma_day:
    for company in company_list:
        col = f"MA for {ma} days"
        company[col] = company["Adj Close"].rolling(ma).mean()

# ---------------------------------------------
# 3. PLOTS
# ---------------------------------------------
fig, axes = plt.subplots(2, 2, figsize=(15, 10))

AAPL[['Adj Close', 'MA for 10 days', 'MA for 20 days', 'MA for 50 days']].plot(ax=axes[0,0])
axes[0,0].set_title("APPLE")

GOOG[['Adj Close', 'MA for 10 days', 'MA for 20 days', 'MA for 50 days']].plot(ax=axes[0,1])
axes[0,1].set_title("GOOGLE")

MSFT[['Adj Close', 'MA for 10 days', 'MA for 20 days', 'MA for 50 days']].plot(ax=axes[1,0])
axes[1,0].set_title("MICROSOFT")

AMZN[['Adj Close', 'MA for 10 days', 'MA for 20 days', 'MA for 50 days']].plot(ax=axes[1,1])
axes[1,1].set_title("AMAZON")

plt.tight_layout()
plt.show()


# In[8]:


import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# -------------------------------
# 1. Download Stock Data
# -------------------------------
tickers = ["AAPL", "GOOG", "MSFT", "AMZN"]
company_name = ["Apple", "Google", "Microsoft", "Amazon"]

company_list = []

for t in tickers:
    df = yf.download(t, start="2020-01-01", end="2024-01-01", auto_adjust=True)
    df.dropna(inplace=True)
    company_list.append(df)


# -------------------------------
# 2. Compute Daily Return
# -------------------------------
for company in company_list:
    company["Daily Return"] = company["Close"].pct_change()


# -------------------------------
# 3. Plot Histograms
# -------------------------------
plt.figure(figsize=(10, 9))

for i, company in enumerate(company_list):

    plt.subplot(2, 2, i + 1)  # subplot index starts at 1
    
    company["Daily Return"].dropna().hist(bins=50)
    
    plt.xlabel("Daily Return")
    plt.ylabel("Frequency")
    plt.title(company_name[i])

plt.tight_layout()
plt.show()


# In[9]:


import yfinance as yf
import pandas as pd

tech_list = ["AAPL", "GOOG", "MSFT", "AMZN"]

start = "2020-01-01"
end = "2024-01-01"

# Download all tickers at once
data = yf.download(tech_list, start=start, end=end, auto_adjust=True)

# Use Close (since auto_adjust=True removed Adj Close)
closing_df = data["Close"]

# Calculate daily returns
tech_rets = closing_df.pct_change()

print(tech_rets.head())


# In[10]:


# Comparing Google to itself should show a perfectly linear relationship
sns.jointplot(x='GOOG', y='GOOG', data=tech_rets, kind='scatter', color='seagreen')


# In[11]:


# We'll use joinplot to compare the daily returns of Google and Microsoft
sns.jointplot(x='GOOG', y='MSFT', data=tech_rets, kind='scatter')


# In[12]:


sns.pairplot(tech_rets, kind='reg')


# In[13]:


# Set up our figure by naming it returns_fig, call PairPLot on the DataFrame
return_fig = sns.PairGrid(tech_rets.dropna())

# Using map_upper we can specify what the upper triangle will look like.
return_fig.map_upper(plt.scatter, color='purple')

# We can also define the lower triangle in the figure, inclufing the plot type (kde) 
# or the color map (BluePurple)
return_fig.map_lower(sns.kdeplot, cmap='cool_d')

# Finally we'll define the diagonal as a series of histogram plots of the daily return
return_fig.map_diag(plt.hist, bins=30)


# In[14]:


# Set up our figure by naming it returns_fig, call PairPLot on the DataFrame
returns_fig = sns.PairGrid(closing_df)

# Using map_upper we can specify what the upper triangle will look like.
returns_fig.map_upper(plt.scatter,color='purple')

# We can also define the lower triangle in the figure, inclufing the plot type (kde) or the color map (BluePurple)
returns_fig.map_lower(sns.kdeplot,cmap='cool_d')

# Finally we'll define the diagonal as a series of histogram plots of the daily return
returns_fig.map_diag(plt.hist,bins=30)


# In[15]:


plt.figure(figsize=(12, 10))

plt.subplot(2, 2, 1)
sns.heatmap(tech_rets.corr(), annot=True, cmap='summer')
plt.title('Correlation of stock return')

plt.subplot(2, 2, 2)
sns.heatmap(closing_df.corr(), annot=True, cmap='summer')
plt.title('Correlation of stock closing price')


# In[16]:


rets = tech_rets.dropna()

area = np.pi * 20

plt.figure(figsize=(10, 8))
plt.scatter(rets.mean(), rets.std(), s=area)
plt.xlabel('Expected return')
plt.ylabel('Risk')

for label, x, y in zip(rets.columns, rets.mean(), rets.std()):
    plt.annotate(label, xy=(x, y), xytext=(50, 50), textcoords='offset points', ha='right', va='bottom', 
                 arrowprops=dict(arrowstyle='-', color='blue', connectionstyle='arc3,rad=-0.3'))


# In[17]:


import yfinance as yf
import pandas as pd
from datetime import datetime

# Get stock quote using yfinance
df = yf.download('AAPL', start='2020-01-01', end=datetime.now())

df


# In[18]:


plt.figure(figsize=(12,6))
plt.title('Close Price History')
plt.plot(df['Close'])
plt.xlabel('Date', fontsize=12)
plt.ylabel('Close Price USD ($)', fontsize=10)
plt.show()


# In[19]:


# Create a new dataframe with only the 'Close column 
data = df.filter(['Close'])
# Convert the dataframe to a numpy array
dataset = data.values
# Get the number of rows to train the model on
training_data_len = int(np.ceil( len(dataset) * .95 ))

training_data_len


# In[20]:


# Fix: Use correct column
if 'Close' in df.columns:
    data = df[['Close']]
elif 'Adj Close' in df.columns:
    data = df[['Adj Close']].rename(columns={'Adj Close': 'Close'})
else:
    raise ValueError("No 'Close' or 'Adj Close' column found in dataframe!")
    
dataset = data.values


# In[21]:


from sklearn.preprocessing import MinMaxScaler

scaler = MinMaxScaler(feature_range=(0,1))
scaled_data = scaler.fit_transform(dataset)

scaled_data


# In[22]:


train_data = scaled_data[0:int(training_data_len), :]
# Split the data into x_train and y_train data sets
x_train = []
y_train = []

for i in range(60, len(train_data)):
    x_train.append(train_data[i-60:i, 0])
    y_train.append(train_data[i, 0])
    if i<= 61:
        print(x_train)
        print(y_train)
        print()
        
# Convert the x_train and y_train to numpy arrays 
x_train, y_train = np.array(x_train), np.array(y_train)

# Reshape the data
x_train = np.reshape(x_train, (x_train.shape[0], x_train.shape[1], 1))
# x_train.shape


# In[23]:


from keras.models import Sequential
from keras.layers import Dense, LSTM

# Build the LSTM model
model = Sequential()
model.add(LSTM(128, return_sequences=True, input_shape= (x_train.shape[1], 1)))
model.add(LSTM(64, return_sequences=False))
model.add(Dense(25))
model.add(Dense(1))

# Compile the model
model.compile(optimizer='adam', loss='mean_squared_error')

# Train the model
model.fit(x_train, y_train, batch_size=1, epochs=1)


# In[29]:


training_data_len = int(len(dataset) * 0.8)
train_data = scaled_data[:training_data_len]
x_train = []
y_train = []

for i in range(60, len(train_data)):
    x_train.append(train_data[i-60:i, 0])
    y_train.append(train_data[i, 0])

x_train = np.array(x_train)
y_train = np.array(y_train)

# Reshape (LSTM requirement)
x_train = np.reshape(x_train, (x_train.shape[0], x_train.shape[1], 1))
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, LSTM

model = Sequential()
model.add(LSTM(50, return_sequences=True, input_shape=(x_train.shape[1], 1)))
model.add(LSTM(50, return_sequences=False))
model.add(Dense(25))
model.add(Dense(1))

model.compile(optimizer='adam', loss='mean_squared_error')
model.fit(x_train, y_train, batch_size=32, epochs=5)
test_data = scaled_data[training_data_len-60:]

x_test = []
y_test = dataset[training_data_len :]
`
for i in range(60, len(test_data)):
    x_test.append(test_data[i-15:i, 0])

x_test = np.array(x_test)
x_test = np.reshape(x_test, (x_test.shape[0], x_test.shape[1], 1))
predictions = model.predict(x_test)
predictions = scaler.inverse_transform(predictions)


# In[36]:


# Plot the data
train = data[:training_data_len]
valid = data[training_data_len:]
valid['Predictions'] = predictions

plt.figure(figsize=(10,6))
plt.title('Model')
plt.xlabel('DATE', fontsize=10)
plt.ylabel('Close Price USD ($)', fontsize=10)
plt.plot(train['Close'])
plt.plot(valid[['Close', 'Predictions']])
plt.legend(['Train', 'Val', 'Predictions'], loc='lower right')
plt.show()


# In[47]:


valid


# In[ ]:




