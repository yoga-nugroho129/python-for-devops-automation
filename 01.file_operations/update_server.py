def update_server_config(filepath, key, value):
    with open(filepath, 'r') as file:
        lines = file.readlines()

    with open(filepath, 'w') as file:
        for line in lines:
            key_line = line.split("=")[0]
            if key in key_line:
                file.write(key + "=" + value + "\n")
            else:
                file.write(line)

config_file = "server.conf"
key_to_update = "MAX_CONNECTIONS"
value_to_update = "800"

update_server_config(config_file, key_to_update, value_to_update)
