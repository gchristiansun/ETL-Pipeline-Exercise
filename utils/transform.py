import pandas as pd

def transform_to_DataFrame(data):
    """Mengubah data menjadi DataFrame"""
    df = pd.DataFrame(data)
    return df

def transform_data(data, exchange_rate):
    """Fungsi Melakukan tranformasi data dengan menerima param data(dataframe) dan nilai tukar mata uang"""

    # Clean Price
    data['Price_in_dolar'] = pd.to_numeric(
        data['Price']
        .str.replace('$', '', regex=False)
        .str.strip(),
        errors='coerce'
    )

    # Clean Rating
    data['Rating'] = pd.to_numeric(
        data['Rating']
        .str.replace('⭐', '', regex=False)
        .str.replace('/ 5', '', regex=False)
        .str.replace('Rating: ', '', regex=False)
        .str.strip(),
        errors='coerce'
    )
    
    # Clean Colors 
    data['Colors'] = pd.to_numeric(
        data['Colors']
        .str.replace('Colors', '', regex=False)
        .str.strip(),
        errors='coerce'
    )

    # Clean Size
    data['Size'] = (
        data['Size']
        .str.replace('Size:', '', regex=False)
        .str.strip()
    )

    # Clean Gender
    data['Gender'] = (
        data['Gender']
        .str.replace('Gender:', '', regex=False)
        .str.strip()
    )

    # Drop Invalid
    data = data.dropna(subset=['Price_in_dolar', 'Rating'])

    # Drop Duplicates
    data = data.drop_duplicates()

    # Convert to Rupiah
    data['Price_in_rupiah'] = (
        data['Price_in_dolar'] * exchange_rate
    ).astype(int)

    # Drop Raw Column
    data = data.drop(columns=['Price'])

    # Change Data Type
    data['Rating'] = data['Rating'].astype('float')
    data['Gender'] = data['Gender'].astype('category')
    data['Colors'] = data['Colors'].astype('int')
    data['Size'] = data['Size'].astype('string')


    return data