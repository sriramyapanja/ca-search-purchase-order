import pandas as pd
pd.set_option('display.width', 600)
pd.set_option('display.max_columns', 20)

class PurchaseOrderRepository:
    # class for data persistence
    @staticmethod
    def load_purchase_order_csv():
        # load datafile in csv format
        try:
            return pd.read_csv(
                filepath_or_buffer="../../data/purchase-order-data-2012-2015-.csv",
                delimiter=",",
                encoding="utf-8"
            )
        except Exception as e:
            print("Error loading data file: " + str(e))

# module test (guarded to avoid printing on import)
if __name__ == "__main__":
    repository = PurchaseOrderRepository()
    print(repository.load_purchase_order_csv())
