import { createFileRoute } from "@tanstack/react-router";
import formBg from "../assets/bg-form.jpg";
import RegisterForm from "../components/RegisterForm";

export const Route = createFileRoute('/')({
  component: RegisterView,
});

export default function RegisterView() {
  return (
    <main
      style={{ backgroundImage: `url(${formBg})` }}
      className="relative isolate flex flex-col min-h-screen w-full items-center justify-center bg-cover bg-center bg-no-repeat px-4 py-8 gap-2 before:content-[''] before:absolute before:inset-0 before:-z-10 before:bg-gradient-to-br before:from-purple-900/75 before:via-violet-950/80 before:to-slate-950/90"
    >
      <header className="flex flex-col w-4xl gap-4 rounded-lg border border-gray-200 bg-white p-4 sm:p-6">
        <h2 className="text-4xl font-bold">
          Sign up for our upcoming 5K & 10K Race!
        </h2>
        <p>
          Whether you're chasing a personal record or running for fun, we have a
          spot for you. Both the 5K and 10K routes feature scenic city
          views,hydration stations, and chip timing. Registration is $25 and
          includes your race kit and medal. Register now before prices go up!
        </p>
      </header>
      <RegisterForm />
    </main>
  );
}
