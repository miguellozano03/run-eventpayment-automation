import { createFileRoute } from "@tanstack/react-router";
import formBg from "../assets/bg-form.jpg";

export const Route = createFileRoute("/successful")({
  component: SuccessfulRegisterView,
});

export default function SuccessfulRegisterView() {
  return (
    <main
      style={{ backgroundImage: `url(${formBg})` }}
      className="relative isolate flex flex-col min-h-screen w-full items-center justify-center bg-cover bg-center bg-no-repeat px-4 py-8 gap-2 before:content-[''] before:absolute before:inset-0 before:-z-10 before:bg-gradient-to-br before:from-purple-900/75 before:via-violet-950/80 before:to-slate-950/90"
    >
      <div className="flex w-full max-w-2xl flex-col gap-3 rounded-lg border border-gray-200 bg-white p-5 shadow-xs sm:gap-4 sm:p-8">
        <h2 className="text-xl font-semibold tracking-tight text-gray-900 sm:text-2xl">
          You&apos;re in! Registration successful.
        </h2>
        <p className="text-sm leading-relaxed text-gray-600 sm:text-base">
          Thank you for signing up for the 5K / 10K Race. We&apos;ve sent a
          confirmation email with your registration details and bib number. Lace
          up your shoes and see you at the starting line!
        </p>
      </div>
    </main>
  );
}
