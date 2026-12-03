import sys

from spark import session

spark = session()
for arg in sys.argv[1:]:
    text = open(arg).read() if arg.endswith(".sql") else arg
    for statement in filter(str.strip, text.split(";")):
        result = spark.sql(statement)
        if statement.strip().upper().startswith("EXPLAIN"):
            print(result.collect()[0][0])
        else:
            result.show(truncate=False)
