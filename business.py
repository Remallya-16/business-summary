import sys 
if len(sys.argv) == 5:
    shopname = sys.argv[1]
    ownername = sys.argv[2]
    gst = float(sys.argv[3])
    total_sales = float(sys.argv[4])
    print("user provided details:")
else:
    print("No inputs given- using default values:")
    shopname = "kirani shop"
    ownername = "kishore"
    gst = 5.0
    total_sales = 25000.0 

    print("Shop Name:", shopname)
    print("Owner Name:", ownername)
    print("GST :", gst)
    print("Total sales:", total_sales)
