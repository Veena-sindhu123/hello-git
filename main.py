while True:

    query = input("Ask: ")

    if query.lower() == "exit":
        break

    response = router(query)

    print("\nResponse:")
    print(response)