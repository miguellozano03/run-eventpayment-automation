import { forwardRef, type InputHTMLAttributes } from "react";
import { useForm, type SubmitHandler } from "react-hook-form";
import { useNavigate } from "@tanstack/react-router";

const inputClassName =
  "w-full min-w-0 rounded-sm border border-gray-400 px-2 py-1.5";

type RegisterFormValues = {
  firstname: string;
  lastname: string;
  document_id: string;
  birthday: string;
  phone_number: string;
  email: string;
  blood_type: string;
  eps: string;
  emergency_contact_name: string;
  emergency_contact_phone: string;
  tshirt_size: "xs" | "s" | "m" | "l" | "xl";
  category: "FIVE_K" | "TEN_K";
};

type FormInputProps = InputHTMLAttributes<HTMLInputElement> & {
  label: string;
  id: string;
  error?: string;
};

const FormInput = forwardRef<HTMLInputElement, FormInputProps>(
  ({ label, id, error, ...props }, ref) => (
    <div className="flex min-w-0 flex-col gap-1">
      <label htmlFor={id}>{label}</label>
      <input
        {...props}
        ref={ref}
        id={id}
        aria-invalid={!!error}
        aria-describedby={error ? `${id}-error` : undefined}
        className={`${inputClassName} ${error ? "border-red-500" : ""}`}
      />
      {error && (
        <p id={`${id}-error`} role="alert" className="text-sm text-red-600">
          {error}
        </p>
      )}
    </div>
  ),
);
FormInput.displayName = "FormInput";

/* ---------- Formulario ---------- */

export default function RegisterForm() {
  const {
    register,
    handleSubmit,
    formState: { errors, isSubmitting },
  } = useForm<RegisterFormValues>({
    defaultValues: {
      tshirt_size: "m",
      category: "FIVE_K",
    },
  });
  const navigate = useNavigate();

  const onSubmit: SubmitHandler<RegisterFormValues> = async (data) => {
    const payload = {
      ...data,
      emergency_contact_name: data.emergency_contact_name || null,
      emergency_contact_phone: data.emergency_contact_phone || null,
    };
    try {
      const response = await fetch("http://127.0.0.1:8000/registrations", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      if (!response.ok) {
        const error = await response.json();
        console.error("Registration failed ", error);
        return;
      }
      await navigate({ to: "/successful" });
    } catch (error) {
      console.error("Request failed: ", error);
    }
  };

  return (
    <form
      onSubmit={handleSubmit(onSubmit)}
      noValidate
      className="mx-auto flex w-full max-w-4xl flex-col gap-6"
    >
      <section
        aria-labelledby="runner-information-heading"
        className="flex flex-col gap-4 rounded-lg border border-gray-200 bg-white p-4 sm:p-6"
      >
        <h2 id="runner-information-heading" className="text-lg font-semibold">
          Runner Information
        </h2>
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 sm:grid-rows-3">
          <FormInput
            id="firstname"
            label="First name"
            type="text"
            placeholder="Your firstname"
            error={errors.firstname?.message}
            {...register("firstname", { required: "First name is required" })}
          />
          <FormInput
            id="lastname"
            label="Last name"
            type="text"
            placeholder="Your lastname"
            error={errors.lastname?.message}
            {...register("lastname", { required: "Last name is required" })}
          />
          <FormInput
            id="document_id"
            label="Document ID"
            type="text"
            placeholder="Your document id"
            error={errors.document_id?.message}
            {...register("document_id", {
              required: "Document ID is required",
              pattern: { value: /^\d{6,10}$/, message: "Enter 6 to 10 digits" },
            })}
          />
          <FormInput
            id="birthday"
            label="Enter your birthday"
            type="date"
            error={errors.birthday?.message}
            {...register("birthday", { required: "Birthday is required" })}
          />
          <FormInput
            id="email"
            label="Email"
            type="email"
            placeholder="you@example.com"
            error={errors.email?.message}
            {...register("email", {
              required: "Email is required",
              pattern: {
                value: /^[^\s@]+@[^\s@]+\.[^\s@]+$/,
                message: "Enter a valid email",
              },
            })}
          />
          <div>
            <FormInput
              id="phone_number"
              label="Phone number"
              type="tel"
              placeholder="Your phone number"
              error={errors.phone_number?.message}
              {...register("phone_number", {
                required: "Phone number is required",
                pattern: {
                  value: /^\d{10}$/,
                  message: "Enter a 10-digit number",
                },
              })}
            />
          </div>
        </div>
      </section>

      <section
        aria-labelledby="emergency-information-heading"
        className="flex flex-col gap-4 rounded-lg border border-gray-200 bg-white p-4 sm:p-6"
      >
        <h2
          id="emergency-information-heading"
          className="text-lg font-semibold"
        >
          Emergency Information
        </h2>
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
          <FormInput
            id="blood-type"
            label="Blood type"
            type="text"
            placeholder="Your blood type"
            error={errors.blood_type?.message}
            {...register("blood_type", { required: "Blood type is required" })}
          />
          <FormInput
            id="eps"
            label="EPS"
            type="text"
            placeholder="Your EPS"
            error={errors.eps?.message}
            {...register("eps", { required: "EPS is required" })}
          />
          <FormInput
            id="emergency_contact_name"
            label="Emergency contact name"
            type="text"
            placeholder="Your emergency contact name"
            error={errors.emergency_contact_name?.message}
            {...register("emergency_contact_name")}
          />
          <FormInput
            id="emergency_contact_phone"
            label="Emergency contact phone"
            type="tel"
            placeholder="Your emergency contact phone"
            error={errors.emergency_contact_phone?.message}
            {...register("emergency_contact_phone", {
              pattern: {
                value: /^\d{10}$/,
                message: "Enter a 10-digit number",
              },
            })}
          />
        </div>
      </section>

      <section
        aria-labelledby="registration-information-heading"
        className="flex flex-col gap-4 rounded-lg border border-gray-200 bg-white p-4 sm:p-6"
      >
        <h2
          id="registration-information-heading"
          className="text-lg font-semibold"
        >
          Registration Information
        </h2>
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
          <div className="flex flex-col gap-1">
            <label htmlFor="tshirt_size">Choose your t-shirt size</label>
            <select
              id="tshirt_size"
              className={inputClassName}
              {...register("tshirt_size")}
            >
              <option value="xs">XS</option>
              <option value="s">S</option>
              <option value="m">M</option>
              <option value="l">L</option>
              <option value="xl">XL</option>
            </select>
          </div>
          <div className="flex flex-col gap-1">
            <label htmlFor="category">Choose your race category</label>
            <select
              id="category"
              className={inputClassName}
              {...register("category")}
            >
              <option value="FIVE_K">5K</option>
              <option value="TEN_K">10K</option>
            </select>
          </div>
        </div>
      </section>

      <div className="flex justify-end">
        <button
          type="submit"
          disabled={isSubmitting}
          className="w-full cursor-pointer rounded-sm border border-purple-400/30 bg-gradient-to-br from-purple-600 via-violet-600 to-indigo-700 px-4 py-2 font-medium text-white shadow-md shadow-purple-950/40 transition hover:from-purple-500 hover:via-violet-500 hover:to-indigo-600 active:scale-[0.99] disabled:cursor-not-allowed disabled:opacity-60 sm:w-auto"
        >
          {isSubmitting ? "Registering..." : "Register"}
        </button>
      </div>
    </form>
  );
}
