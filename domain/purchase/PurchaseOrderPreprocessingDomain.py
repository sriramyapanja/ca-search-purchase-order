import pandas as pd

from domain.purchase.PurchaseOrderRepository import PurchaseOrderRepository


pd.set_option('display.width', 600)
pd.set_option('display.max_columns', 20)


class PurchaseOrderPreprocessingDomain:
    "class for preprocessed and clean dataset"

    def __init__(self):
        self.purchaseOrderRepository = PurchaseOrderRepository()
        self.df_purchase_order = self.purchaseOrderRepository.load_purchase_order_csv()
        pass

    def set_dataframe_index(self):
        "Defines the index of the dataframe"

        try:
            self.df_purchase_order.index += 1
            
        except Exception as e:
            print("error setting index:" + e.__str__())

    def delete_columns(self):
        "delete unused columns"

        try:
            list_remove_columns = [ 'Purchase Date', 'Fiscal Year', 'LPA Number', 'Requisition Number', 'Acquisition Type', 'Sub-Acquisition Type', 'Acquisition Method', 'Sub-Acquisition Method', 'Supplier Code', 'Supplier Qualifications', 'Supplier Zip Code', 'CalCard',  'Classification Codes', 'Normalized UNSPSC', 'Commodity Title', 'Class Title', 'Family', 'Family Title', 'Segment', 'Segment Title', 'Location', 'REMOVE AMERISOURCE']

            self.df_purchase_order.drop(list_remove_columns, axis=1, inplace=True)

            print(self.df_purchase_order.columns)
            print(self.df_purchase_order)
        except Exception as e:
            print("error deleting columns:" + e.__str__())

    def rename_columns_name(self):
        "renames columns names"
        try:
            dict_new_column_names = {
                "Creation Date": "creation_date",
                "Purchase Order Number": "purchase_order_number",
                "Department Name": "department_name",
                "Supplier Name": "supplier_name",
                "Item Name": "item_name",
                "Item Description": "item_description",
                "Quantity": "quantity",
                "Unit Price": "unit_price",
                "Total Price": "total_price",
                "Class": "class"
            }

            # Use DataFrame.rename, not Index.rename
            self.df_purchase_order.rename(columns=dict_new_column_names, inplace=True)

            # Show the standardized columns to verify
            print(list(self.df_purchase_order.columns))
        except Exception as e:
            print("error renaming dataframe columns:" + e.__str__())



# Create instance and run methods in correct sequence
purchaseOrderPreprocessingDomain = PurchaseOrderPreprocessingDomain()

# Run methods in correct order:
purchaseOrderPreprocessingDomain.set_dataframe_index()
purchaseOrderPreprocessingDomain.rename_columns_name()  # Rename BEFORE deleting
purchaseOrderPreprocessingDomain.delete_columns()