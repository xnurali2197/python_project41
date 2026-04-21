class RoleBasedSystem:
    def __init__(self):
        self.roles = {}
        self.users = {}

    def add_role(self, role_name, permissions):
        self.roles[role_name] = permissions

    def remove_role(self, role_name):
        if role_name in self.roles:
            del self.roles[role_name]

    def add_user(self, user_name, role_name):
        if role_name in self.roles:
            self.users[user_name] = role_name
        else:
            raise ValueError("Role does not exist")

    def remove_user(self, user_name):
        if user_name in self.users:
            del self.users[user_name]

    def get_user_role(self, user_name):
        return self.users.get(user_name)

    def has_permission(self, user_name, permission):
        role_name = self.get_user_role(user_name)
        if role_name:
            return permission in self.roles[role_name]
        return False

    def add_permission_to_role(self, role_name, permission):
        if role_name in self.roles:
            self.roles[role_name].append(permission)

    def remove_permission_from_role(self, role_name, permission):
        if role_name in self.roles:
            if permission in self.roles[role_name]:
                self.roles[role_name].remove(permission)

class User:
    def __init__(self, name, role_system):
        self.name = name
        self.role_system = role_system

    def has_permission(self, permission):
        return self.role_system.has_permission(self.name, permission)

    def get_role(self):
        return self.role_system.get_user_role(self.name)

class Administrator(User):
    def __init__(self, name, role_system):
        super().__init__(name, role_system)

    def add_user(self, user_name, role_name):
        self.role_system.add_user(user_name, role_name)

    def remove_user(self, user_name):
        self.role_system.remove_user(user_name)

    def add_role(self, role_name, permissions):
        self.role_system.add_role(role_name, permissions)

    def remove_role(self, role_name):
        self.role_system.remove_role(role_name)

system = RoleBasedSystem()
system.add_role("admin", ["read", "write", "delete"])
system.add_role("user", ["read"])

admin = Administrator("admin", system)
admin.add_user("user1", "user")
admin.add_user("user2", "admin")

print(system.get_user_role("user1"))
print(system.get_user_role("user2"))

print(admin.has_permission("read"))
print(admin.has_permission("write"))

system.add_permission_to_role("user", "write")
print(system.has_permission("user1", "write"))

system.remove_permission_from_role("admin", "delete")
print(system.has_permission("user2", "delete"))