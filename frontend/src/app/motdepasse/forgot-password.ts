import { Component, signal } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormBuilder, FormGroup, ReactiveFormsModule, Validators } from '@angular/forms';
import { HttpClient } from '@angular/common/http';
import { RouterModule } from '@angular/router';
import { environment } from '../../environments/environements';

@Component({
  selector: 'app-forgot-password',
  standalone: true,
  imports: [CommonModule, ReactiveFormsModule, RouterModule],
  templateUrl: './forgot-password.html'
})
export class ForgotPasswordComponent {
  forgotForm: FormGroup;
  // Signaux : garantissent le rendu après un subscribe (mode zoneless)
  message = signal('');
  errorMessage = signal('');
  loading = signal(false);

  constructor(private fb: FormBuilder, private http: HttpClient) {
    this.forgotForm = this.fb.group({
      email: ['', [Validators.required, Validators.email]]
    });
  }

  onSubmit() {
    if (this.forgotForm.invalid) return;

    this.loading.set(true);
    this.message.set('');
    this.errorMessage.set('');

    // Port 3000 au lieu de 5000 pour correspondre à Flask
    this.http.post(`${environment.apiUrl}/api/forgot-password`, this.forgotForm.value)
      .subscribe({
        next: (res: any) => {
          this.message.set(res.message);
          this.loading.set(false);
        },
        error: (err: unknown) => {
          this.errorMessage.set(this.getErrorMessage(err));
          this.loading.set(false);
        }
      });
  }

  private getErrorMessage(err: unknown): string {
    if (typeof err === 'object' && err !== null && 'error' in err) {
      const payload = err.error;
      if (typeof payload === 'object' && payload !== null && 'error' in payload) {
        const message = payload.error;
        if (typeof message === 'string') return message;
      }
    }

    return 'Impossible d’envoyer le lien pour le moment. Réessayez plus tard.';
  }
}