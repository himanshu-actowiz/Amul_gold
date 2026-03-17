import json
from lxml import html
from utils import read_htmlFile, load_xpaths
from db_config import create_table, insert_into_db

#html file path
base_path = r"C:\Users\hemanshu.marwadi\Desktop\Himanshu Marwadi\x-path\Amul-Gold\Amul_gold.html"
#xpath_json file path
xpath_file = r"C:\Users\hemanshu.marwadi\Desktop\Himanshu Marwadi\x-path\Amul-Gold\xpaths.json"

TABLE_NAME = "amul_gold_products"

#extrat html file data
def parsel_data(html_file, xpaths):
    tree = html.fromstring(html_file) #convert a string

    #clean data
    script_text = tree.xpath(xpaths['brand_name_xpath'])
    script_text = script_text[0].strip()

    data = json.loads(script_text)
    products = data[0]

    amul_milk = {}
    
    #parsel data
    amul_milk['brand'] = products.get('brand', {}).get('name')
    amul_milk['name'] = products.get('name')
    amul_milk['description'] = products.get('description')
    amul_milk['sku'] = products.get('sku')
    amul_milk['category'] = products.get('category')
    amul_milk['rating'] = products.get('aggregateRating', {}).get('ratingValue')
    amul_milk['review_count'] = products.get('aggregateRating', {}).get('reviewCount')
    amul_milk['rating_count'] = products.get('aggregateRating', {}).get('ratingCount')
    amul_milk['rating_type'] = products.get('aggregateRating', {}).get('@type')
    amul_milk['price'] = products.get('offers', {}).get('price')
    amul_milk['price_currency'] = products.get('offers', {}).get('priceCurrency')
    amul_milk['availability'] = products.get('offers', {}).get('availability')
    amul_milk['item_condition'] = products.get('offers', {}).get('itemCondition')
    amul_milk['country'] = products.get('offers', {}).get('hasMerchantReturnPolicy', {}).get('applicableCountry')
    amul_milk['return_description'] = products.get('offers', {}).get('hasMerchantReturnPolicy', {}).get('description')
    amul_milk['img'] = json.dumps(products.get('image'))

    return amul_milk


#main fun
def main():
    create_table(table_name=TABLE_NAME)
    raw = read_htmlFile(base_path)
    xpath = load_xpaths(xpath_file)
    data = parsel_data(raw, xpath)
    insert_into_db(table_name=TABLE_NAME, data=data)


if __name__ == "__main__":
    main()