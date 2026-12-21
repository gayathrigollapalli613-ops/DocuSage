import { UserButton, useUser } from "@clerk/react";


function Navbar() {
  const { user } = useUser();

  const displayName =
    user?.firstName ||
    user?.primaryEmailAddress?.emailAddress ||
    "User";

  return (
    <header className="navbar">
      <div className="brand">
        <div className="brand-icon">D</div>
        <span>DocuSage</span>
      </div>

      <div className="navbar-right">
        <div className="user-info">
          <span className="user-greeting">Welcome back,</span>
          <strong>{displayName}</strong>
        </div>

        <UserButton />
      </div>
    </header>
  );
}

export default Navbar;