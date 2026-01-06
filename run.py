# print("### RUN.PY IS EXECUTING ###")

# from app import create_app

# app = create_app()

# print("### URL MAP ###")
# print(app.url_map)
# print("###############")


# """if __name__ == "__main__":
#     app.run(debug=True, use_reloader=False)
# """

# if __name__ == "__main__":
#     app.run(debug=True, port=5001)


from app import create_app

app = create_app()

print("### RUN.PY IS EXECUTING ###")
print("### URL MAP ###")
print(app.url_map)
print("###############")

if __name__ == "__main__":
    app.run(debug=True, port=5001)
