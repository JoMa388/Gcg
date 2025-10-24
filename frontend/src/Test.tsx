export default function Test() {
  return (
    <div className="min-h-screen bg-gradient-to-b from-slate-900 to-slate-800 flex items-center justify-center p-6">
      <div className="w-full max-w-md bg-white/10 backdrop-blur-lg rounded-2xl p-8 shadow-xl border border-white/10">
        <header className="mb-6 text-center">
          <h1 className="text-2xl font-semibold text-white">GCG Simulator</h1>
        </header>


        <form className="flex flex-col gap-4">
          <label className="flex flex-col text-slate-300 text-sm">
            Email
            <input type="email" placeholder="you@example.com" className="mt-2 p-3 rounded-lg bg-white/5 border border-white/10 focus:outline-none" />
          </label>


          <label className="flex flex-col text-slate-300 text-sm">
            Password
            <input type="password" placeholder="••••••••" className="mt-2 p-3 rounded-lg bg-white/5 border border-white/10 focus:outline-none" />
          </label>


          <div className="flex items-center justify-between text-sm text-slate-300">
            <label className="flex items-center gap-2">
              <input type="checkbox" className="w-4 h-4" />
              <span>Remember me</span>
            </label>
            <button className="underline">Forgot Password?</button>
          </div>


          <button type="button" className="mt-4 w-full py-3 rounded-lg font-semibold bg-gradient-to-r from-indigo-500 to-emerald-400 text-white shadow-md">Sign in</button>


          <p className="text-center text-slate-400 text-sm mt-3">
            Don’t have an account? <a href="/signup" className="underline">Sign up</a>
          </p>
        </form>
      </div>
    </div>
  );
}
