
from domain.purchase.PurchaseOrderRepository import PurchaseOrderRepository


class PurchaseOrderStatistics:
    # STATISTICS CLASS #

    def __init__(self):
        self.PurchaseOrderRepository = PurchaseOrderRepository()
        self.df_purchase_order = self.PurchaseOrderRepository.load_purchase_order_csv()

    def view_statistics(self):
        # view statistics
        try:
            print("___> Dataset Purchase Order (head):")
            print(self.df_purchase_order.head(5))

            print("\n---> Total Rows Dataset Purchase Order:")
            print(self.df_purchase_order.shape[0])  # or len(self.df_purchase_order)

            print("\n---> Columns Dataset Purchase Order:")
            print(list(self.df_purchase_order.columns))

            print("\n---> Total Columns Dataset Purchase Order:")
            print(self.df_purchase_order.shape[1])

            print("\n---> First Row (optional):")
            print(self.df_purchase_order.iloc[0])  # use iloc for row-by-position

            print("\n---> Describing the Dataset Purchase Order:")
            print(self.df_purchase_order.describe(include='all'))

            # Adjust these column names if they differ in your CSV
            print("\n---> Unique values from column Supplier Name:")
            print(self.df_purchase_order['Supplier Name'].unique())

            print("\n---> Count of unique Department Name values:")
            print(self.df_purchase_order['Department Name'].nunique())

        except Exception as e:
            print("error to show statistics: " + str(e))


if __name__ == "__main__":
    stats = PurchaseOrderStatistics()
    stats.view_statistics()